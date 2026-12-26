"""Tests for SARIF 2.1.0 rendering of Proofline review outcomes."""

from __future__ import annotations

import json
from uuid import UUID

import pytest

from proofline import AssessmentGap, CheckGap, CustomerReviewDetail, ReviewOutcome, review_sarif
from tests import fixtures


def _review_with_findings(
    findings: list[dict[str, object]], *, lane: str = "env"
) -> CustomerReviewDetail:
    raw = fixtures.review("COMPLETED")
    if lane == "env":
        raw["assessments"][0]["findings"] = findings
        raw["finding_count"] = len(findings)
    else:
        raw["assessments"] = []
        raw["assessment_count"] = 0
        code = fixtures.code_assessment("COMPLETED")
        code["findings"] = findings
        raw["code_assessment"] = code
        raw["finding_count"] = len(findings)
    return CustomerReviewDetail.from_dict(raw)


def test_review_sarif_renders_completed_env_findings_and_locations() -> None:
    f1 = fixtures.finding()
    f1["severity"] = "SERIOUS"
    f1["finding_fingerprint"] = "fp-abc-123"
    f1["remediation"] = "Move blocking I/O onto an executor."
    f1["evidence_refs"] = [
        {
            "kind": "repository_file",
            "label": "src/handler.py:12-18",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "repository_path": "/src/handler.py",
            "start_line": 12,
            "end_line": 18,
        },
        {
            "kind": "repository_file",
            "label": "src/db.py:4",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "repository_path": "src/db.py",
            "start_line": 4,
            "end_line": 4,
        },
    ]
    f2 = fixtures.finding()
    f2["id"] = "00000000-0000-4000-8000-000000000099"
    f2["severity"] = "WARNING"
    f2["rule_refs"] = []
    f2["lifecycle_state"] = "RESOLVED"

    review = _review_with_findings([f1, f2], lane="env")
    outcome = ReviewOutcome(
        status="COMPLETED",
        review_url="https://proofline.sh/r/1",
        review=review,
    )

    doc = review_sarif(outcome)
    assert doc["version"] == "2.1.0"
    run = doc["runs"][0]
    assert run["invocations"][0]["executionSuccessful"] is True
    assert "toolExecutionNotifications" not in run["invocations"][0]
    assert len(run["results"]) == 1

    res = run["results"][0]
    assert res["ruleId"] == "no-sync-io-in-handlers"
    assert res["level"] == "error"
    assert res["partialFingerprints"] == {"proofline/findingFingerprint/v1": "fp-abc-123"}
    loc = res["locations"][0]["physicalLocation"]
    assert loc["artifactLocation"]["uri"] == "src/handler.py"
    assert loc["region"] == {"startLine": 12, "endLine": 18}
    assert len(res["relatedLocations"]) == 1
    assert res["relatedLocations"][0]["physicalLocation"]["artifactLocation"]["uri"] == "src/db.py"
    assert "Remediation: Move blocking I/O" in res["message"]["text"]

    # Deterministic JSON output
    assert json.dumps(doc, sort_keys=True) == json.dumps(review_sarif(outcome), sort_keys=True)

    # include_resolved=True surfaces RESOLVED findings too
    doc_all = review_sarif(outcome, include_resolved=True)
    assert len(doc_all["runs"][0]["results"]) == 2
    assert doc_all["runs"][0]["results"][1]["level"] == "warning"
    assert doc_all["runs"][0]["results"][1]["ruleId"] == "proofline/security"
    assert "partialFingerprints" not in doc_all["runs"][0]["results"][1]


def test_review_sarif_marks_incomplete_and_gap_outcomes_unsuccessful() -> None:
    gap = AssessmentGap(
        assessment_id=UUID("00000000-0000-4000-8000-000000000004"),
        status="INCOMPLETE",
        reason_codes=("WORLD_UNAVAILABLE",),
        incompleteness_kind="EVIDENCE_UNAVAILABLE",
        checks=(CheckGap(name="iam-policy", outcome="UNKNOWN", lifecycle="GATING"),),
    )
    outcome = ReviewOutcome(
        status="INCOMPLETE",
        review_url="https://proofline.sh/r/2",
        review=None,
        gaps=(gap,),
        reason="Infrastructure state could not be read.",
    )

    doc = review_sarif(outcome)
    inv = doc["runs"][0]["invocations"][0]
    assert inv["executionSuccessful"] is False
    notes = inv["toolExecutionNotifications"]
    assert len(notes) == 2
    assert notes[0]["descriptor"]["id"] == "proofline/outcome/incomplete"
    assert notes[1]["descriptor"]["id"] == "proofline/assessment/gap"
    assert "WORLD_UNAVAILABLE" in notes[1]["message"]["text"]
    assert doc["runs"][0]["results"] == []


def test_review_sarif_supports_code_lane_rejects_traversal_and_withheld() -> None:
    f_ok = fixtures.finding()
    f_ok["severity"] = "WARNING"
    f_ok["evidence_refs"] = [
        {
            "kind": "repository_file",
            "label": "../escape.py:1",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "repository_path": "../escape.py",
            "start_line": 1,
        }
    ]
    f_withheld = fixtures.finding()
    f_withheld["id"] = "00000000-0000-4000-8000-000000000088"
    f_withheld["risk_domain"] = "[withheld: environment value]"

    review = _review_with_findings([f_ok, f_withheld], lane="code")
    outcome = ReviewOutcome(
        status="COMPLETED",
        review_url="https://proofline.sh/r/3",
        review=review,
    )

    doc = review_sarif(outcome)
    run = doc["runs"][0]
    assert len(run["results"]) == 1
    assert "locations" not in run["results"][0]
    assert run["results"][0]["properties"]["lane"] == "code"
    notes = run["invocations"][0]["toolExecutionNotifications"]
    assert any(n["descriptor"]["id"] == "proofline/finding/withheld" for n in notes)


def test_review_sarif_rejects_invalid_input_type() -> None:
    with pytest.raises(TypeError):
        review_sarif("not-an-outcome")  # type: ignore[arg-type]
