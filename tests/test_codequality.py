from __future__ import annotations

from types import SimpleNamespace
from uuid import UUID

import pytest

from proofline._generated.models.customer_code_assessment import CustomerCodeAssessment
from proofline._generated.models.customer_evidence_ref import CustomerEvidenceRef
from proofline._generated.models.customer_finding import CustomerFinding
from proofline._transport import ProoflineError
from proofline.codequality import review_codequality
from proofline.outcomes import ReviewOutcome

FINDING_ID = UUID("11111111-1111-4111-8111-111111111111")
ASSESSMENT_ID = UUID("22222222-2222-4222-8222-222222222222")
HEAD = "b" * 40


def finding(**overrides: object) -> CustomerFinding:
    values: dict[str, object] = {
        "claim": "The bucket policy allows a public read.",
        "comment_reactions": [],
        "evidence_refs": [file_ref()],
        "id": FINDING_ID,
        "impact": "Objects can be read without authentication.",
        "lifecycle_state": "NEW",
        "risk_domain": "terraform",
        "rule_refs": [],
        "severity": "SERIOUS",
        "symbols": [],
        "finding_fingerprint": "bucket-public-read",
    }
    values.update(overrides)
    return CustomerFinding(**values)  # type: ignore[arg-type]


def file_ref(**overrides: object) -> CustomerEvidenceRef:
    values: dict[str, object] = {
        "kind": "repository_file",
        "label": "terraform/bucket.tf:12",
        "provenance_status": "VERIFIED_REPOSITORY_READ",
        "repository_path": "terraform/bucket.tf",
        "start_line": 12,
        "end_line": 14,
        "commit_sha": HEAD,
    }
    values.update(overrides)
    return CustomerEvidenceRef(**values)  # type: ignore[arg-type]


def outcome(
    findings: list[CustomerFinding] | None,
    *,
    status: str = "COMPLETED",
) -> ReviewOutcome:
    code = None
    if findings is not None:
        code = CustomerCodeAssessment(
            base_commit_sha="a" * 40,
            findings=findings,
            head_commit_sha=HEAD,
            id=ASSESSMENT_ID,
            status="COMPLETED",
        )
    review = SimpleNamespace(code_assessment=code, head_commit_sha=HEAD)
    return ReviewOutcome(
        status=status,  # type: ignore[arg-type]
        review_url="https://proofline.sh/reviews/1",
        review=review,
    )


def test_serious_finding_becomes_a_gitlab_code_quality_entry() -> None:
    rows = review_codequality(outcome([finding()]))
    assert rows == [
        {
            "description": "The bucket policy allows a public read.",
            "check_name": "terraform",
            "fingerprint": "bucket-public-read",
            "severity": "critical",
            "location": {"path": "terraform/bucket.tf", "lines": {"begin": 12, "end": 14}},
        }
    ]


def test_warning_is_minor_and_uses_the_finding_id_without_a_fingerprint() -> None:
    rows = review_codequality(outcome([finding(severity="WARNING", finding_fingerprint=None)]))
    assert rows[0]["severity"] == "minor"
    assert rows[0]["fingerprint"] == str(FINDING_ID)


def test_a_finding_without_a_verified_head_file_is_left_out() -> None:
    bare = finding(
        evidence_refs=[
            CustomerEvidenceRef(
                kind="workflow_run",
                label="ci",
                provenance_status="RECORDED_READ",
            )
        ]
    )
    other_commit = finding(evidence_refs=[file_ref(commit_sha="c" * 40)])
    unresolved = finding(evidence_refs=[file_ref(provenance_status="LEGACY_UNSTRUCTURED")])
    parent = finding(evidence_refs=[file_ref(repository_path="../bucket.tf")])
    resolved = finding(lifecycle_state="RESOLVED")
    rows = review_codequality(
        outcome([bare, other_commit, unresolved, parent, resolved, finding()])
    )
    assert [row["fingerprint"] for row in rows] == ["bucket-public-read"]


def test_no_code_assessment_is_an_empty_report() -> None:
    assert review_codequality(outcome(None)) == []


def test_a_mismatched_head_is_refused() -> None:
    review = outcome([finding()])
    review.review.head_commit_sha = "d" * 40
    with pytest.raises(ProoflineError):
        review_codequality(review)


def test_unfinished_review_is_refused() -> None:
    with pytest.raises(ProoflineError):
        review_codequality(outcome([finding()], status="INCOMPLETE"))


def test_unknown_severity_is_refused() -> None:
    with pytest.raises(ProoflineError):
        review_codequality(outcome([finding(severity="NOTE")]))


def test_outcome_type_is_required() -> None:
    with pytest.raises(TypeError):
        review_codequality("review")  # type: ignore[arg-type]
