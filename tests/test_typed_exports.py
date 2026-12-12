from __future__ import annotations

import datetime
import json
import subprocess
import sys
from pathlib import Path
from typing import Any
from uuid import UUID

import httpx2
import pytest

from proofline import ProoflineError
from proofline.exports import (
    ExportPage,
    TypedExportPage,
    decode_export,
    decode_export_row,
    decode_typed_export_page,
)

ORG_ID = UUID("00000000-0000-4000-8000-000000000001")
REPO_ID = UUID("00000000-0000-4000-8000-000000000002")
REVIEW_ID = UUID("00000000-0000-4000-8000-000000000003")
ASSESSMENT_ID = UUID("00000000-0000-4000-8000-000000000004")
FINDING_ID = UUID("00000000-0000-4000-8000-000000000005")
VALIDATION_ID = UUID("00000000-0000-4000-8000-000000000006")


def _sample_row(dataset: str, *, version: int = 1) -> dict[str, Any]:
    if dataset == "reviews":
        return {
            "created_at": "2026-10-15T12:00:00Z",
            "dataset_version": 1,
            "kind": "PULL_REQUEST",
            "organization_id": str(ORG_ID),
            "review_id": str(REVIEW_ID),
            "status": "COMPLETED",
            "trigger_origin": "AUTOMATIC",
            "pull_request_number": 42,
            "repository_id": str(REPO_ID),
            "repository_full_name": "acme/infra",
        }
    if dataset == "findings":
        return {
            "assessment_id": str(ASSESSMENT_ID),
            "claim": "IAM role allows wildcard assume-role.",
            "created_at": "2026-10-15T12:00:00Z",
            "dataset_version": version,
            "evidence_refs": [{"id": "ev_1", "kind": "repository_file_at_commit"}],
            "finding_id": str(FINDING_ID),
            "impact": "Cross-account privilege escalation.",
            "lane": "ENVIRONMENT",
            "lifecycle_state": "NEW",
            "organization_id": str(ORG_ID),
            "review_id": str(REVIEW_ID),
            "risk_domain": "SECURITY",
            "severity": "SERIOUS",
            "environment_id": str(ORG_ID),
        }
    if dataset == "finding_outcomes":
        drilldown = {"group_key": "acme/infra", "selector": "outcome", "outcome": "FIXED"}
        return {
            "code_changed": {
                "count": 1,
                "drilldown": {"group_key": "acme/infra", "selector": "code_changed"},
            },
            "dataset_version": 1,
            "external_validation_denominator": 2,
            "from": "2026-10-01T00:00:00Z",
            "group_by": "repository",
            "key": str(REPO_ID),
            "limitations": [],
            "name": "acme/infra",
            "organization_id": str(ORG_ID),
            "outcomes": [
                {
                    "count": 1,
                    "drilldown": drilldown,
                    "outcome": "FIXED",
                    "validation_sources": {"console": 1, "github_reply": 0, "proofline": 0},
                }
            ],
            "post_merge": {
                "judged": 1,
                "outcomes": [
                    {
                        "count": 1,
                        "drilldown": {
                            "group_key": "acme/infra",
                            "selector": "post_merge",
                            "post_merge": "ADDRESSED",
                        },
                        "outcome": "ADDRESSED",
                    }
                ],
            },
            "published": 2,
            "to": "2026-10-25T00:00:00Z",
        }
    if dataset == "finding_validations":
        return {
            "created_at": "2026-10-15T12:00:00Z",
            "dataset_version": version,
            "finding_id": str(FINDING_ID),
            "lane": "CODE",
            "organization_id": str(ORG_ID),
            "review_id": str(REVIEW_ID),
            "source": "github_comment",
            "validation": "FIXED",
            "validation_id": str(VALIDATION_ID),
            "actor_login": "octocat",
        }
    if dataset == "spend":
        return {
            "account_kind": "TENANT_CREDENTIAL",
            "dataset_version": 1,
            "day": "2026-10-15T00:00:00Z",
            "debits": 3,
            "microcredits": 2_500_000,
            "organization_id": str(ORG_ID),
            "own_key_microcredits": 500_000,
            "plan_microcredits": 2_000_000,
        }
    raise AssertionError(f"Unexpected dataset: {dataset}")


def test_decode_export_row_and_page_cover_all_five_datasets() -> None:
    from proofline import models

    reviews = decode_export_row("reviews", _sample_row("reviews"))
    assert isinstance(reviews, models.ReviewsExportRow)
    assert reviews.review_id == REVIEW_ID
    assert reviews.pull_request_number == 42
    assert reviews.created_at == datetime.datetime(2026, 10, 15, 12, 0, tzinfo=datetime.UTC)

    findings = decode_export_row("findings", _sample_row("findings", version=2))
    assert isinstance(findings, models.FindingsExportRow)
    assert findings.dataset_version == 2
    assert findings.evidence_refs[0].id == "ev_1"

    outcomes = decode_export_row("finding_outcomes", _sample_row("finding_outcomes"))
    assert isinstance(outcomes, models.FindingOutcomesExportRow)
    assert outcomes.from_ == datetime.datetime(2026, 10, 1, 0, 0, tzinfo=datetime.UTC)
    assert outcomes.outcomes[0].validation_sources.console == 1

    validations = decode_export_row(
        "finding_validations", _sample_row("finding_validations", version=2)
    )
    assert isinstance(validations, models.FindingValidationsExportRow)
    assert validations.validation_id == VALIDATION_ID

    spend = decode_export_row("spend", _sample_row("spend"))
    assert isinstance(spend, models.SpendExportRow)
    assert spend.microcredits == 2_500_000

    ndjson_text = json.dumps(_sample_row("spend")) + "\n"
    raw_page = decode_export(
        httpx2.Response(
            200,
            content=ndjson_text.encode(),
            headers={
                "Content-Type": "application/x-ndjson",
                "X-Proofline-Export-Version": "1",
                "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
                "X-Proofline-Export-Next-Cursor": "cur-1",
            },
        ),
        "ndjson",
        "spend",
    )
    typed_page = decode_typed_export_page(raw_page, "spend")
    assert isinstance(typed_page, TypedExportPage)
    assert typed_page.format == "ndjson"
    assert typed_page.version == 1
    assert typed_page.settled_until == "2026-10-25T00:00:00Z"
    assert typed_page.next_cursor == "cur-1"
    assert typed_page.text == ndjson_text
    assert typed_page.rows == [spend]


def test_decode_typed_export_page_preserves_empty_ndjson_and_refuses_csv_or_unknown() -> None:
    empty_page = ExportPage("ndjson", "", [], 1, "2026-10-25T00:00:00Z", None)
    typed_empty = decode_typed_export_page(empty_page, "reviews")
    assert typed_empty.rows == []
    assert typed_empty.next_cursor is None

    csv_page = ExportPage("csv", "dataset_version\n", [], 1, "2026-10-25T00:00:00Z", None)
    with pytest.raises(ValueError, match="ndjson"):
        decode_typed_export_page(csv_page, "reviews")

    with pytest.raises(ValueError, match="dataset"):
        decode_export_row("unknown", {})  # type: ignore[arg-type]


@pytest.mark.parametrize(
    ("dataset", "mutation"),
    [
        ("reviews", {"dataset_version": True}),
        ("reviews", {"dataset_version": "1"}),
        ("reviews", {"pull_request_number": True}),
        ("reviews", {"trigger_origin": 123}),
        ("reviews", {"kind": "NOT_A_KIND"}),
        ("reviews", {"organization_id": 123}),
        ("spend", {"debits": True}),
        ("spend", {"microcredits": "2500000"}),
        ("spend", {"own_key_microcredits": False}),
        ("spend", {"free_review_microcredits": None}),
        ("spend", {"organization_microcredits": None}),
        ("spend", {"own_key_microcredits": None}),
        ("spend", {"plan_microcredits": None}),
        ("findings", {"claim": 99}),
        ("findings", {"evidence_refs": {}}),
        ("finding_outcomes", {"limitations": "not-a-list"}),
        ("finding_outcomes", {"outcomes": {}}),
        ("finding_outcomes", {"post_merge": {"judged": 1, "outcomes": {}}}),
        ("finding_validations", {"actor_github_user_id": True}),
        ("reviews", {"dataset_version": 2}),
        ("spend", {"dataset_version": 2}),
        ("finding_outcomes", {"dataset_version": 2}),
        ("findings", {"dataset_version": 3}),
        ("finding_validations", {"dataset_version": 0}),
        ("reviews", {"repository_id": "not-a-uuid"}),
        ("reviews", {"completed_at": "not-a-date"}),
        ("reviews", {"completed_at": 123}),
        ("findings", {"environment_id": "not-a-uuid"}),
        ("findings", {"repository_id": 456}),
        ("findings", {"series_id": "bad-uuid"}),
        ("finding_validations", {"actor_user_id": "not-a-uuid"}),
        ("finding_validations", {"expires_at": "bad-iso"}),
        ("finding_validations", {"environment_id": 999}),
        (
            "finding_outcomes",
            {
                "code_changed": {
                    "count": 1,
                    "drilldown": {
                        "group_key": "acme/infra",
                        "selector": "outcome",
                        "outcome": "NOT_AN_OUTCOME",
                    },
                }
            },
        ),
        (
            "finding_outcomes",
            {
                "code_changed": {
                    "count": 1,
                    "drilldown": {
                        "group_key": "acme/infra",
                        "selector": "post_merge",
                        "post_merge": "NOT_POST_MERGE",
                    },
                }
            },
        ),
    ],
)
def test_decode_export_row_rejects_malformed_or_bool_for_int_fields(
    dataset: str, mutation: dict[str, Any]
) -> None:
    row = _sample_row(dataset)
    row.update(mutation)
    with pytest.raises(ProoflineError) as caught:
        decode_export_row(dataset, row)  # type: ignore[arg-type]
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


@pytest.mark.parametrize("bad_row", [None, [], "row", 42])
def test_decode_export_row_rejects_non_mapping_rows(bad_row: Any) -> None:
    with pytest.raises(ProoflineError) as caught:
        decode_export_row("reviews", bad_row)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


@pytest.mark.parametrize(
    "bad_evidence",
    [
        "not-a-dict",
        {"code_changed": 1},
        {"code_changed": True, "reply_only": 0, "verified": 0},
    ],
)
def test_decode_export_row_rejects_invalid_nested_fixed_evidence(bad_evidence: Any) -> None:
    row = _sample_row("finding_outcomes")
    row["outcomes"][0]["evidence"] = bad_evidence
    with pytest.raises(ProoflineError) as caught:
        decode_export_row("finding_outcomes", row)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 200


def test_decode_export_row_accepts_v1_v2_nulls_evidence_and_future_keys() -> None:
    from proofline import models

    findings_v1 = decode_export_row("findings", _sample_row("findings", version=1))
    assert findings_v1.dataset_version == 1

    validations_v1 = decode_export_row(
        "finding_validations", _sample_row("finding_validations", version=1)
    )
    assert validations_v1.dataset_version == 1

    review_with_nulls = _sample_row("reviews")
    review_with_nulls.update(
        {
            "completed_at": None,
            "repository_id": None,
            "pull_request_number": None,
            "repository_full_name": None,
            "future_column": "forward-compatible",
        }
    )
    parsed_review = decode_export_row("reviews", review_with_nulls)
    assert parsed_review.completed_at is None
    assert parsed_review.repository_id is None
    assert parsed_review["future_column"] == "forward-compatible"

    outcomes_row = _sample_row("finding_outcomes")
    outcomes_row["outcomes"][0]["evidence"] = {
        "code_changed": 1,
        "reply_only": 0,
        "verified": 2,
    }
    parsed_outcomes = decode_export_row("finding_outcomes", outcomes_row)
    assert isinstance(parsed_outcomes.outcomes[0].evidence, models.FindingOutcomesFixedEvidence)
    assert parsed_outcomes.outcomes[0].evidence.verified == 2


def test_decode_export_preserves_non_200_success_status_on_invalid_payload() -> None:
    malformed_206 = httpx2.Response(
        206,
        content=b'{"dataset_version":2}\n',
        headers={
            "Content-Type": "application/x-ndjson",
            "X-Proofline-Export-Version": "1",
            "X-Proofline-Export-Settled-Until": "2026-10-25T00:00:00Z",
        },
    )
    with pytest.raises(ProoflineError) as caught:
        decode_export(malformed_206, "ndjson", "reviews")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"
    assert caught.value.status == 206


def test_decode_typed_export_page_rejects_version_mismatch_with_page_header() -> None:
    page = ExportPage(
        "ndjson",
        json.dumps(_sample_row("findings", version=1)) + "\n",
        [_sample_row("findings", version=1)],
        2,
        "2026-10-25T00:00:00Z",
        None,
    )
    with pytest.raises(ProoflineError) as caught:
        decode_typed_export_page(page, "findings")
    assert caught.value.type == "urn:proofline:sdk:invalid-response"


@pytest.mark.parametrize(
    ("dataset", "field", "bad_value"),
    [
        ("reviews", "created_at", "2026-10-15"),
        ("reviews", "created_at", "2026-10-15T12:00:00"),
        ("reviews", "completed_at", "2026-10-15"),
        ("reviews", "completed_at", "2026-10-15T12:00:00"),
        ("findings", "created_at", "2026-10-15"),
        ("findings", "created_at", "2026-10-15T12:00:00"),
        ("finding_outcomes", "from", "2026-10-01"),
        ("finding_outcomes", "from", "2026-10-01T00:00:00"),
        ("finding_outcomes", "to", "2026-10-15"),
        ("finding_outcomes", "to", "2026-10-15T00:00:00"),
        ("finding_validations", "created_at", "2026-10-15"),
        ("finding_validations", "created_at", "2026-10-15T12:00:00"),
        ("finding_validations", "expires_at", "2026-10-20"),
        ("finding_validations", "expires_at", "2026-10-20T00:00:00"),
        ("spend", "day", "2026-10-15"),
        ("spend", "day", "2026-10-15T00:00:00"),
        ("reviews", "created_at", "2026-10-15T12:00:00+00:60"),
        ("reviews", "completed_at", "2026-10-15T12:00:00+24:00"),
        ("spend", "day", "2026-10-15T00:00:00-23:60"),
    ],
)
def test_decode_export_row_rejects_date_only_and_naive_timestamps(
    dataset: Any, field: str, bad_value: str
) -> None:
    row = _sample_row(dataset)
    row[field] = bad_value
    with pytest.raises(ProoflineError) as caught:
        decode_export_row(dataset, row)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"


def test_decode_export_row_accepts_offset_rfc3339_timestamps() -> None:
    row = _sample_row("reviews")
    row["created_at"] = "2026-10-15T12:00:00.123456+05:30"
    row["completed_at"] = "2026-10-15t12:05:00.25z"
    parsed = decode_export_row("reviews", row)
    assert parsed.created_at.utcoffset() == datetime.timedelta(hours=5, minutes=30)
    assert parsed.completed_at is not None
    assert parsed.completed_at.utcoffset() == datetime.timedelta(0)
    assert row["completed_at"] == "2026-10-15t12:05:00.25z"

    spend_row = _sample_row("spend")
    spend_row["day"] = "2026-10-15t00:00:00z"
    parsed_spend = decode_export_row("spend", spend_row)
    assert parsed_spend.day.utcoffset() == datetime.timedelta(0)


def test_decode_export_row_rejects_nested_key_value_pair_arrays() -> None:
    bad_findings = _sample_row("findings")
    bad_findings["evidence_refs"] = [[["id", "ev-1"], ["kind", "file"]]]
    with pytest.raises(ProoflineError) as caught:
        decode_export_row("findings", bad_findings)
    assert caught.value.type == "urn:proofline:sdk:invalid-response"

    pair_cases: list[Any] = [
        lambda r: r.__setitem__(
            "code_changed", [["count", 1], ["drilldown", {"group_key": "all"}]]
        ),
        lambda r: r["code_changed"].__setitem__("drilldown", [["group_key", "all"]]),
        lambda r: r.__setitem__(
            "outcomes",
            [
                [
                    ["count", 1],
                    ["outcome", "FIXED"],
                    ["drilldown", {"group_key": "all"}],
                    ["validation_sources", {"console": 0, "github_reply": 0, "proofline": 1}],
                ]
            ],
        ),
        lambda r: r["outcomes"][0].__setitem__("drilldown", [["group_key", "all"]]),
        lambda r: r["outcomes"][0].__setitem__(
            "validation_sources", [["console", 0], ["github_reply", 0], ["proofline", 1]]
        ),
        lambda r: r["outcomes"][0].__setitem__(
            "evidence", [["code_changed", 1], ["reply_only", 0], ["verified", 1]]
        ),
        lambda r: r.__setitem__("post_merge", [["judged", 1], ["outcomes", []]]),
        lambda r: r["post_merge"].__setitem__(
            "outcomes",
            [[["count", 1], ["outcome", "FIXED"], ["drilldown", {"group_key": "all"}]]],
        ),
        lambda r: r["post_merge"]["outcomes"][0].__setitem__("drilldown", [["group_key", "all"]]),
    ]
    for mutate in pair_cases:
        bad_outcomes = _sample_row("finding_outcomes")
        mutate(bad_outcomes)
        with pytest.raises(ProoflineError) as caught:
            decode_export_row("finding_outcomes", bad_outcomes)
        assert caught.value.type == "urn:proofline:sdk:invalid-response"


def test_typed_export_overloads_narrow_row_types_for_mypy(tmp_path: Path) -> None:
    snippet = tmp_path / "typed_export_check.py"
    snippet.write_text(
        "\n".join(
            [
                "from proofline import (",
                "    ExportDataset,",
                "    ExportPage,",
                "    ExportRow,",
                "    TypedExportPage,",
                "    decode_export_row,",
                "    decode_typed_export_page,",
                "    models,",
                ")",
                "",
                "def check(",
                "    page: ExportPage, raw: dict[str, object], dataset: ExportDataset",
                ") -> None:",
                '    row: models.ReviewsExportRow = decode_export_row("reviews", raw)',
                "    typed_page: TypedExportPage[models.SpendExportRow] = (",
                '        decode_typed_export_page(page, "spend")',
                "    )",
                "    generic_row: ExportRow = decode_export_row(dataset, raw)",
                "    generic_page: (",
                "        TypedExportPage[models.ReviewsExportRow]",
                "        | TypedExportPage[models.FindingsExportRow]",
                "        | TypedExportPage[models.FindingOutcomesExportRow]",
                "        | TypedExportPage[models.FindingValidationsExportRow]",
                "        | TypedExportPage[models.SpendExportRow]",
                "    ) = decode_typed_export_page(page, dataset)",
                "    generic: ExportRow = row",
                "    _ = (typed_page.rows, generic_row, generic_page.rows, generic)",
            ]
        )
    )
    subprocess.run(
        [sys.executable, "-m", "mypy", "--cache-dir", str(tmp_path / "mypy-cache"), str(snippet)],
        cwd=Path(__file__).resolve().parents[1],
        check=True,
    )
