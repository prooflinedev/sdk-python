"""Export page decoding, row versions and row bounds."""

from __future__ import annotations

import csv
import io
import json
from urllib.parse import urlsplit

import pytest

from proofline import ProoflineError
from proofline._generated.models.export_review_kind import ExportReviewKind
from proofline._generated.models.reviews_export_row import ReviewsExportRow

from .client_session import MODES, call, session
from .fixtures import ASSESSMENT, FINDING, ORG, REPOSITORY, REVIEW, TOKEN
from .http_server import Reply, Request, Server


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


@MODES
@pytest.mark.parametrize("format", ["csv", "ndjson"])
async def test_export_row_count_is_bounded(mode: str, format: str) -> None:
    count = 100_001
    if format == "csv":
        body = ("dataset_version\n" + "1\n" * count).encode()
        content_type = "text/csv"
    else:
        body = b'{"dataset_version":1}\n' * count
        content_type = "application/x-ndjson"

    def respond(request: Request, index: int) -> Reply:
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
            with pytest.raises(ProoflineError) as raised:
                await call(
                    client,
                    "export_reviews",
                    ORG,
                    "reviews",
                    format=format,
                    from_time="2026-10-01T00:00:00Z",
                    to_time="2026-10-25T00:00:00Z",
                )
    assert raised.value.type == "urn:proofline:sdk:invalid-response"
