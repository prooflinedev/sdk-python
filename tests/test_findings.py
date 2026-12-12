from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from proofline import CustomerReviewDetail, ReviewOutcome, extract_findings
from tests import fixtures


def _make_finding(
    finding_id: str,
    *,
    severity: str = "SERIOUS",
    risk_domain: str = "SECURITY",
    lifecycle_state: str = "NEW",
    paths: tuple[str, ...] = (),
    validation: str | None = None,
) -> dict[str, object]:
    payload = fixtures.finding()
    payload["id"] = finding_id
    payload["severity"] = severity
    payload["risk_domain"] = risk_domain
    payload["lifecycle_state"] = lifecycle_state
    payload["evidence_refs"] = [
        {
            "kind": "repository_file",
            "label": f"{path}:1-5",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "repository_path": path,
            "start_line": 1,
            "end_line": 5,
        }
        for path in paths
    ]
    if validation is not None:
        payload["latest_validation"] = {
            "recorded_at": datetime(2026, 1, 2, tzinfo=UTC).isoformat(),
            "source": "UI",
            "validation": validation,
        }
    return payload


def test_extract_findings_from_assessments_dedups_sorts_and_excludes_withheld() -> None:
    f_warn = _make_finding(
        "00000000-0000-4000-8000-000000000101",
        severity="WARNING",
        risk_domain="RELIABILITY",
        paths=("src/worker.py",),
    )
    f_serious = _make_finding(
        "00000000-0000-4000-8000-000000000102",
        severity="SERIOUS",
        risk_domain="SECURITY",
        paths=("src/auth.py", "src/auth.py", "src/routes.py"),
    )
    f_withheld = _make_finding(
        "00000000-0000-4000-8000-000000000103",
        severity="SERIOUS",
        risk_domain="[withheld: environment value]",
    )

    a1 = fixtures.assessment()
    a1["id"] = "00000000-0000-4000-8000-000000000011"
    a1["environment_display_name"] = "prod-us"
    a1["findings"] = [f_warn, f_withheld]

    a2 = fixtures.assessment()
    a2["id"] = "00000000-0000-4000-8000-000000000012"
    a2["environment_display_name"] = "staging-eu"
    a2["findings"] = [f_warn, f_serious]

    review_dict = fixtures.review()
    review_dict["assessment_count"] = 2
    review_dict["assessments"] = [a1, a2]
    detail = CustomerReviewDetail.from_dict(review_dict)
    outcome = ReviewOutcome(
        status="COMPLETED", review_url="https://proofline.sh/r/1", review=detail
    )

    result = extract_findings(outcome)
    assert len(result) == 2
    assert result.withheld_count == 1
    assert result.serious_count == 1
    assert result.warning_count == 1
    assert [item.finding.id for item in result] == [
        UUID("00000000-0000-4000-8000-000000000102"),
        UUID("00000000-0000-4000-8000-000000000101"),
    ]
    assert result.items[0].repository_paths == ("src/auth.py", "src/routes.py")
    assert result.items[1].environment_display_name == "prod-us"

    with_dups = extract_findings(detail, deduplicate=False, include_withheld=True)
    assert len(with_dups) == 4
    assert with_dups.withheld_count == 1


def test_extract_findings_code_only_and_env_precedence() -> None:
    code_finding = _make_finding(
        "00000000-0000-4000-8000-000000000201",
        severity="SERIOUS",
        paths=("app/main.py",),
    )
    code_dict = fixtures.code_assessment()
    code_dict["findings"] = [code_finding]

    code_only_review = fixtures.review()
    code_only_review["assessment_count"] = 0
    code_only_review["assessments"] = []
    code_only_review["code_assessment"] = code_dict
    detail = CustomerReviewDetail.from_dict(code_only_review)

    extracted = extract_findings(detail)
    assert len(extracted) == 1
    assert extracted.items[0].source == "code_assessment"
    assert extracted.items[0].environment_display_name is None
    assert extracted.items[0].assessment_id == fixtures.CODE_ASSESSMENT

    # When ENV assessments are present, code_assessment is never used as a substitute.
    mixed_review = fixtures.review()
    mixed_review["assessment_count"] = 1
    mixed_review["code_assessment"] = code_dict
    assert len(extract_findings(CustomerReviewDetail.from_dict(mixed_review))) == 0


def test_extract_findings_filters_and_grouping() -> None:
    f_open = _make_finding(
        "00000000-0000-4000-8000-000000000301",
        severity="SERIOUS",
        risk_domain="SECURITY",
        lifecycle_state="NEW",
        paths=("api/auth.py",),
        validation="CONFIRMED",
    )
    f_dismissed = _make_finding(
        "00000000-0000-4000-8000-000000000302",
        severity="SERIOUS",
        risk_domain="SECURITY",
        lifecycle_state="UNCHANGED",
        validation="DISMISSED",
    )
    f_resolved = _make_finding(
        "00000000-0000-4000-8000-000000000303",
        severity="WARNING",
        risk_domain="RELIABILITY",
        lifecycle_state="RESOLVED",
        paths=("api/db.py",),
    )

    review_dict = fixtures.review()
    review_dict["assessments"][0]["findings"] = [f_open, f_dismissed, f_resolved]
    detail = CustomerReviewDetail.from_dict(review_dict)

    actionable = extract_findings(detail, actionable_only=True)
    assert [item.finding.id for item in actionable] == [
        UUID("00000000-0000-4000-8000-000000000301")
    ]
    assert actionable.actionable_count == 1

    all_findings = extract_findings(detail)
    assert set(all_findings.by_risk_domain()) == {"SECURITY", "RELIABILITY"}
    assert set(all_findings.by_file()) == {"api/auth.py", "api/db.py"}
    assert "<unattributed>" in all_findings.by_file(include_unattributed=True)

    reintroduced_or_new = extract_findings(detail, lifecycle_states=("NEW", "REINTRODUCED"))
    assert len(reintroduced_or_new) == 1
    assert extract_findings(None).items == ()
