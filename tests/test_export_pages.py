from __future__ import annotations

from typing import Any
from urllib.parse import parse_qs, urlsplit

import pytest

from proofline import (
    ProoflineError,
)

from .client_session import MODES, STRUCTURED_QUERY, call, collect, session
from .fixtures import (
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
