from __future__ import annotations

import csv
import io
import json
from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest

from proofline import (
    ProoflineError,
)
from proofline._generated.models.export_review_kind import ExportReviewKind
from proofline._generated.models.reviews_export_row import ReviewsExportRow

from .client_session import MODES, STRUCTURED_QUERY, call, collect, session
from .fixtures import (
    ASSESSMENT,
    FINDING,
    ORG,
    REPOSITORY,
    REVIEW,
    TOKEN,
    page,
)
from .http_server import Reply, Request, Server


@MODES
async def test_cursor_pagination_preserves_filters_and_refuses_cycles_or_bounds(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert urlsplit(request.path).path == f"/api/v1/organizations/{ORG}/reviews"
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        query = parse_qs(urlsplit(request.path).query)
        assert query["repository"] == [str(REPOSITORY)]
        assert query["status"] == ["COMPLETED"]
        assert query["limit"] == ["2"]
        assert query["query"] == [STRUCTURED_QUERY]
        assert query["search"] == ["text & space"]
        if index == 0:
            assert "cursor" not in query
        else:
            assert query["cursor"] == ["opaque+/cursor"]
        return Reply(
            body=page(cursor="opaque+/cursor" if index == 0 else None, truncated=index == 0)
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            items = await collect(
                client,
                page_size=2,
                filters={
                    "repository": REPOSITORY,
                    "status": "COMPLETED",
                    "query": STRUCTURED_QUERY,
                    "search": "text & space",
                },
            )
            assert [item.id for item in items] == [REVIEW, REVIEW]
        assert len(server.requests) == 2
    for cursor in ["repeated", None]:
        with Server(
            lambda request, index: Reply(body=page(cursor=cursor, truncated=True))
        ) as server:
            async with session(mode, server.url) as client:
                with pytest.raises(ProoflineError) as raised:
                    await collect(client)
                assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
            assert len(server.requests) <= 2
    with Server(
        lambda request, index: Reply(body=page(cursor=str(index), truncated=True))
    ) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect(client, max_pages=2)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_pages=2 with more pages remaining."
            )
        assert len(server.requests) == 2
    two_items = page()
    two_items["items"].append(dict(two_items["items"][0]))
    with Server(lambda request, index: Reply(body=two_items)) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await collect(client, max_items=1, filters={"cursor": "initial"})
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Review pagination stopped at max_items=1 with more reviews remaining."
            )
    with Server(
        lambda request, index: Reply(
            body=b'{"dataset_version":1}\n',
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": str(index),
            },
        )
    ) as server:
        async with session(mode, server.url) as client:
            iterator = client.iter_export_pages(
                ORG,
                "reviews",
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
                max_pages=2,
            )
            assert (await next_export(iterator)).next_cursor == "0"
            assert (await next_export(iterator)).next_cursor == "1"
            with pytest.raises(ProoflineError) as raised:
                await next_export(iterator)
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Export pagination stopped at max_pages=2 with a cursor remaining; "
                "pass the last page's next_cursor as cursor= to resume."
            )
        assert len(server.requests) == 2


@MODES
@pytest.mark.parametrize("size", [131_072, 131_073, 150_000, 8 * 1024 * 1024 + 1])
async def test_csv_export_preserves_large_cells(mode: str, size: int) -> None:
    claim = 'é, "quoted"\r\n' + "x" * size
    row = {
        "dataset_version": "1",
        "organization_id": str(ORG),
        "repository_id": str(REPOSITORY),
        "review_id": str(REVIEW),
        "assessment_id": str(ASSESSMENT),
        "environment_id": str(ORG),
        "finding_id": str(FINDING),
        "claim": claim,
        "impact": "Synthetic consequence",
        "risk_domain": "SECURITY",
        "severity": "HIGH",
        "lifecycle_state": "OPEN",
        "created_at": "2026-11-16T00:00:00Z",
        "evidence_refs": "[]",
    }
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fieldnames=list(row))
    writer.writeheader()
    writer.writerow(row)
    text = stream.getvalue()
    with Server(
        lambda request, index: Reply(
            body=text.encode(),
            headers={
                "Content-Type": "text/csv",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-11-16T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": "opaque/+cursor",
            },
        )
    ) as server:
        async with session(mode, server.url) as client:
            kwargs = {"from_time": "2026-11-01T00:00:00Z", "to_time": "2026-11-15T00:00:00Z"}
            if size > 8 * 1024 * 1024:
                with pytest.raises(ProoflineError) as caught:
                    await call(client, "export_reviews", ORG, "findings", format="csv", **kwargs)
                assert caught.value.type == "urn:proofline:sdk:invalid-response"
            else:
                page = await call(client, "export_reviews", ORG, "findings", format="csv", **kwargs)
                assert page.rows == [row]
                assert page.text == text
                assert page.version == 1
                assert page.settled_until == "2026-11-16T00:00:00Z"
                assert page.next_cursor == "opaque/+cursor"
        assert len(server.requests) == 1


@MODES
async def test_export_pages_preserve_csv_and_refuse_foreign_cursor(mode: str) -> None:
    def respond(request: Request, index: int) -> Reply:
        query = parse_qs(urlsplit(request.path).query)
        assert request.path.startswith(f"/api/v1/organizations/{ORG}/exports/findings?")
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        if query.get("cursor") == ["refused"]:
            return Reply(status=404, body={"detail": "not found"})
        is_csv = query.get("format") == ["csv"]
        return Reply(
            body=(
                b'dataset_version,claim\r\n2,"comma, quote "" and\nnewline"\r\n'
                if is_csv
                else b'{"dataset_version":2,"claim":"hello"}\n'
            ),
            headers={
                "Content-Type": "text/csv" if is_csv else "application/x-ndjson",
                "X-Proofline-Export-Version": "2",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": "opaque/+cursor",
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            kwargs = {"from_time": "2026-10-01T00:00:00Z", "to_time": "2026-10-25T00:00:00Z"}
            exported = await call(client, "export_reviews", ORG, "findings", format="csv", **kwargs)
            assert exported.rows[0]["claim"] == 'comma, quote " and\nnewline'
            assert exported.next_cursor == "opaque/+cursor"
            exported = await call(
                client, "export_reviews", ORG, "findings", cursor=exported.next_cursor, **kwargs
            )
            assert exported.rows[0]["dataset_version"] == 2
            assert exported.version == 2
            assert "cursor=opaque%2F%2Bcursor" in server.requests[1].path
            with pytest.raises(ProoflineError) as caught:
                await call(client, "export_reviews", ORG, "findings", cursor="refused", **kwargs)
            assert caught.value.status == 404


async def next_export(iterator: Any) -> Any:
    return await anext(iterator) if hasattr(iterator, "__anext__") else next(iterator)


@MODES
@pytest.mark.parametrize("format", ["csv", "ndjson"])
async def test_export_iterator_preserves_filters_and_streams_empty_pages(
    mode: str, format: str
) -> None:
    def respond(request: Request, index: int) -> Reply:
        assert request.path.startswith(f"/api/v1/organizations/{ORG}/exports/finding_outcomes?")
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        query = parse_qs(urlsplit(request.path).query)
        assert query == {
            "from": ["2026-10-01T00:00:00Z"],
            "to": ["2026-10-25T00:00:00Z"],
            "format": [format],
            "group_by": ["repository"],
            "cursor": ["resume/+cursor" if index == 0 else "next/+cursor"],
        }
        headers = {
            "Content-Type": "text/csv" if format == "csv" else "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
        }
        if index == 0:
            headers["X-Proofline-Export-Next-Cursor"] = "next/+cursor"
        body = (
            (
                b"dataset_version,claim\r\n"
                if index == 0
                else b"dataset_version,claim\r\n1,hello\r\n"
            )
            if format == "csv"
            else (b"" if index == 0 else b'{"dataset_version":1,"claim":"hello"}\n')
        )
        return Reply(body=body, headers=headers)

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            iterator = client.iter_export_pages(
                ORG,
                "finding_outcomes",
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
                format=format,
                cursor="resume/+cursor",
                group_by="repository",
                max_pages=2,
            )
            assert not server.requests
            first = await next_export(iterator)
            assert first.rows == []
            assert first.next_cursor == "next/+cursor"
            assert first.version == 1
            assert first.settled_until == "2026-10-25T00:00:00Z"
            assert len(server.requests) == 1
            second = await next_export(iterator)
            assert second.rows[0]["claim"] == "hello"
            assert second.next_cursor is None
            assert second.text.endswith("\n")
            if mode == "sync":
                with pytest.raises(StopIteration):
                    next(iterator)
            else:
                with pytest.raises(StopAsyncIteration):
                    await anext(iterator)
        assert len(server.requests) == 2


@MODES
@pytest.mark.parametrize("failure", ["empty", "repeat", "resume", "cycle", "bound", "refused"])
async def test_export_iterator_refuses_invalid_continuations_and_bounds(
    mode: str, failure: str
) -> None:
    def respond(request: Request, index: int) -> Reply:
        if failure == "refused":
            return Reply(status=404, body={"detail": "not found"})
        cursor = {
            "empty": "",
            "repeat": "next",
            "resume": "initial",
            "cycle": "a" if index % 2 == 0 else "b",
            "bound": str(index),
        }[failure]
        return Reply(
            body=b'{"dataset_version":1}\n',
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": cursor,
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            iterator = client.iter_export_pages(
                ORG,
                "reviews",
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
                max_pages=3,
                cursor="initial" if failure == "resume" else None,
            )
            with pytest.raises(ProoflineError) as raised:
                for _ in range(4):
                    await next_export(iterator)
            if failure == "refused":
                assert raised.value.status == 404
            else:
                suffix = "pagination-limit" if failure == "bound" else "invalid-pagination"
                assert raised.value.type == f"urn:proofline:sdk:{suffix}"
        expected_requests = {
            "empty": 1,
            "repeat": 2,
            "resume": 1,
            "cycle": 3,
            "bound": 3,
            "refused": 1,
        }
        assert len(server.requests) == expected_requests[failure]


@MODES
@pytest.mark.parametrize("bound", [0, -1, 1001, True, 1.5])
async def test_export_iterator_validates_bound_before_requests(mode: str, bound: Any) -> None:
    with Server(lambda request, index: Reply(body={})) as server:
        async with session(mode, server.url) as client:
            iterator = client.iter_export_pages(
                ORG,
                "reviews",
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
                max_pages=bound,
            )
            with pytest.raises(ValueError, match="max_pages"):
                await next_export(iterator)
        assert not server.requests


@MODES
@pytest.mark.parametrize("cursor", ["", "   ", "a b", "a\nb", "x" * 8193, 42, ["a"]])
async def test_export_cursor_is_validated_before_requests(mode: str, cursor: Any) -> None:
    kwargs = {"from_time": "2026-10-01T00:00:00Z", "to_time": "2026-10-25T00:00:00Z"}
    with Server(lambda request, index: Reply(body={})) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ValueError, match="Export cursor"):
                await call(client, "export_reviews", ORG, "reviews", cursor=cursor, **kwargs)
            with pytest.raises(ValueError, match="Export cursor"):
                await next_export(client.iter_export_pages(ORG, "reviews", cursor=cursor, **kwargs))
        assert not server.requests


@MODES
@pytest.mark.parametrize(
    ("cursors", "resume", "yielded"),
    [
        ([""], None, 0),
        (["initial"], "initial", 0),
        (["a", "a"], None, 1),
        (["a", "b", "a"], None, 2),
    ],
    ids=["empty", "resume", "repeat", "cycle"],
)
async def test_export_iterator_never_yields_the_page_with_an_invalid_cursor(
    mode: str, cursors: list[str], resume: str | None, yielded: int
) -> None:
    def respond(request: Request, index: int) -> Reply:
        return Reply(
            body=f'{{"dataset_version":1,"page":{index}}}\n'.encode(),
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": cursors[index],
            },
        )

    pages: list[Any] = []
    with Server(respond) as server:
        async with session(mode, server.url) as client:
            iterator = client.iter_export_pages(
                ORG,
                "reviews",
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
                cursor=resume,
            )
            with pytest.raises(ProoflineError) as raised:
                while True:
                    pages.append(await next_export(iterator))
        assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
        assert [page.rows[0]["page"] for page in pages] == list(range(yielded))
        assert len(server.requests) == yielded + 1


@MODES
@pytest.mark.parametrize(
    ("format", "content_type"),
    [
        ("csv", "Text/CSV; charset=utf-8"),
        ("ndjson", "Application/X-NDJSON; charset=utf-8"),
    ],
)
async def test_export_accepts_case_insensitive_content_type(
    mode: str, format: str, content_type: str
) -> None:
    def respond(request: Request, index: int) -> Reply:
        body = (
            b"dataset_version,claim\n1,hello\n"
            if format == "csv"
            else b'{"dataset_version":1,"claim":"hello"}\n'
        )
        return Reply(
            body=body,
            headers={
                "Content-Type": content_type,
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            page = await call(
                client,
                "export_reviews",
                ORG,
                "findings",
                format=format,
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
            )
            assert page.rows[0]["claim"] == "hello"


@MODES
async def test_export_versions_follow_the_dataset(mode: str) -> None:
    served = {
        "findings": [("1", 1), ("2", 2), ("2", 1), ("3", 3)],
        "finding_validations": [("2", 2)],
        "reviews": [("1", 1), ("2", 2)],
    }

    seen: dict[str, int] = {}

    def respond(request: Request, index: int) -> Reply:
        dataset = urlsplit(request.path).path.rsplit("/", 1)[1]
        seen[dataset] = seen.get(dataset, 0) + 1
        header, row = served[dataset][seen[dataset] - 1]
        return Reply(
            body=json.dumps({"dataset_version": row}).encode() + b"\n",
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": header,
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            kwargs = {"from_time": "2026-10-01T00:00:00Z", "to_time": "2026-10-25T00:00:00Z"}
            outcomes = []
            for dataset, replies in served.items():
                for _ in replies:
                    try:
                        page = await call(client, "export_reviews", ORG, dataset, **kwargs)
                        outcomes.append((dataset, page.version))
                    except ProoflineError as error:
                        outcomes.append((dataset, error.type))
            refused = "urn:proofline:sdk:invalid-response"
            assert outcomes == [
                ("findings", 1),
                ("findings", 2),
                ("findings", refused),
                ("findings", refused),
                ("finding_validations", 2),
                ("reviews", 1),
                ("reviews", refused),
            ]


@MODES
@pytest.mark.parametrize("format", ["csv", "ndjson"])
async def test_review_export_retains_every_recorded_kind(mode: str, format: str) -> None:
    kinds = [
        "PULL_REQUEST",
        "DEPLOYMENT",
        "PATCH",
        "COMMIT",
        "FILES",
        "MERGE_GROUP",
        "REVISION_SCAN",
    ]
    rows = [
        {
            "dataset_version": 1,
            "kind": kind,
            "created_at": "2026-10-24T00:00:00Z",
            "organization_id": str(ORG),
            "review_id": "00000000-0000-7000-8000-000000000002",
            "status": "COMPLETED",
            "trigger_origin": "AUTOMATIC",
        }
        for kind in kinds
    ]

    def respond(request: Request, index: int) -> Reply:
        assert request.path.startswith(f"/api/v1/organizations/{ORG}/exports/reviews?")
        assert request.headers["Authorization"] == f"Bearer {TOKEN}"
        return Reply(
            body=(
                (
                    ",".join(rows[0])
                    + "\r\n"
                    + "".join(",".join(map(str, row.values())) + "\r\n" for row in rows)
                ).encode()
                if format == "csv"
                else ("\n".join(json.dumps(row) for row in rows) + "\n").encode()
            ),
            headers={
                "Content-Type": "text/csv" if format == "csv" else "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
            },
        )

    with Server(respond) as server:
        async with session(mode, server.url) as client:
            page = await call(
                client,
                "export_reviews",
                ORG,
                "reviews",
                format=format,
                from_time="2026-10-01T00:00:00Z",
                to_time="2026-10-25T00:00:00Z",
            )
            assert [row["kind"] for row in page.rows] == kinds
            # The generated wire enum must accept the same retained spellings.
            assert [ExportReviewKind(row["kind"]).value for row in page.rows] == kinds
            if format == "ndjson":
                assert [ReviewsExportRow.from_dict(row).kind.value for row in page.rows] == kinds
            assert page.next_cursor is None


@MODES
async def test_export_ndjson_preserves_unicode_line_separators(mode: str) -> None:
    kwargs = {
        "from_time": "2026-10-01T00:00:00Z",
        "to_time": "2026-10-25T00:00:00Z",
    }

    for separator in ("\x85", "\u2028", "\u2029"):
        row = {
            "dataset_version": 1,
            "claim": f"before{separator}after",
        }
        body = (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")

        def respond(request: Request, index: int) -> Reply:
            return Reply(
                body=body,
                headers={
                    "Content-Type": "application/x-ndjson",
                    "X-Proofline-Export-Version": "1",
                    "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                    "X-Proofline-Export-Next-Cursor": "next-page",
                },
            )

        with Server(respond) as server:
            async with session(mode, server.url) as client:
                exported = await call(
                    client,
                    "export_reviews",
                    ORG,
                    "findings",
                    format="ndjson",
                    **kwargs,
                )

                assert len(exported.rows) == 1
                assert exported.rows[0]["claim"] == row["claim"]
                assert exported.next_cursor == "next-page"


async def _collect_export_rows(iterator: Any) -> list[dict[str, Any]]:
    if hasattr(iterator, "__aiter__"):
        return [row async for row in iterator]
    return list(iterator)


@MODES
async def test_iter_export_rows_streams_ndjson_and_csv_with_empty_page(mode: str) -> None:
    kwargs = {
        "from_time": "2026-10-01T00:00:00Z",
        "to_time": "2026-10-25T00:00:00Z",
    }

    def respond_ndjson(request: Request, index: int) -> Reply:
        pages = [
            (b'{"dataset_version":1,"id":"r1"}\n', "c1"),
            (b"", "c2"),
            (b'{"dataset_version":1,"id":"r2"}\n{"dataset_version":1,"id":"r3"}\n', None),
        ]
        body, next_cursor = pages[index]
        headers = {
            "Content-Type": "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
        }
        if next_cursor is not None:
            headers["X-Proofline-Export-Next-Cursor"] = next_cursor
        return Reply(body=body, headers=headers)

    with Server(respond_ndjson) as server:
        async with session(mode, server.url) as client:
            rows = await _collect_export_rows(
                client.iter_export_rows(ORG, "reviews", format="ndjson", **kwargs)
            )
            assert [row["id"] for row in rows] == ["r1", "r2", "r3"]
        assert len(server.requests) == 3

    def respond_csv(request: Request, index: int) -> Reply:
        if index == 0:
            body = b"dataset_version,id\n1,a\n"
            next_cursor: str | None = "p2"
        else:
            body = b"dataset_version,id\n1,b\n"
            next_cursor = None
        headers = {
            "Content-Type": "text/csv",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
        }
        if next_cursor is not None:
            headers["X-Proofline-Export-Next-Cursor"] = next_cursor
        return Reply(body=body, headers=headers)

    with Server(respond_csv) as server:
        async with session(mode, server.url) as client:
            rows = await _collect_export_rows(
                client.iter_export_rows(ORG, "reviews", format="csv", **kwargs)
            )
            assert [row["id"] for row in rows] == ["a", "b"]
        assert len(server.requests) == 2


@MODES
async def test_iter_export_rows_validates_and_enforces_bounds(mode: str) -> None:
    kwargs = {
        "from_time": "2026-10-01T00:00:00Z",
        "to_time": "2026-10-25T00:00:00Z",
    }

    with Server(lambda request, index: Reply(body=b"")) as server:
        async with session(mode, server.url) as client:
            for bad_max_rows in (0, -1, True, False, 1_000_001):
                with pytest.raises(ValueError, match="max_rows"):
                    await _collect_export_rows(
                        client.iter_export_rows(ORG, "reviews", max_rows=bad_max_rows, **kwargs)
                    )
        assert server.requests == []

    two_rows = b'{"dataset_version":1,"id":"1"}\n{"dataset_version":1,"id":"2"}\n'

    def respond_two(request: Request, index: int) -> Reply:
        return Reply(
            body=two_rows,
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
            },
        )

    with Server(respond_two) as server:
        async with session(mode, server.url) as client:
            rows = await _collect_export_rows(
                client.iter_export_rows(ORG, "reviews", max_rows=2, **kwargs)
            )
            assert [row["id"] for row in rows] == ["1", "2"]
            with pytest.raises(ProoflineError) as raised:
                await _collect_export_rows(
                    client.iter_export_rows(ORG, "reviews", max_rows=1, **kwargs)
                )
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"
            assert raised.value.detail == (
                "Export pagination stopped at max_rows=1 with more rows remaining."
            )

    def respond_page_limit(request: Request, index: int) -> Reply:
        return Reply(
            body=b'{"dataset_version":1,"id":"x"}\n',
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": f"c{index}",
            },
        )

    with Server(respond_page_limit) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await _collect_export_rows(
                    client.iter_export_rows(ORG, "reviews", max_pages=1, **kwargs)
                )
            assert raised.value.type == "urn:proofline:sdk:pagination-limit"

    def respond_cycle(request: Request, index: int) -> Reply:
        return Reply(
            body=b'{"dataset_version":1,"id":"x"}\n',
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": "same-cursor",
            },
        )

    with Server(respond_cycle) as server:
        async with session(mode, server.url) as client:
            with pytest.raises(ProoflineError) as raised:
                await _collect_export_rows(client.iter_export_rows(ORG, "reviews", **kwargs))
            assert raised.value.type == "urn:proofline:sdk:invalid-pagination"
