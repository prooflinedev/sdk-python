"""JUnit XML keeps findings, locations and incompleteness visible to CI."""

from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Any
from uuid import UUID

import pytest

from proofline import ProoflineError, review_junit
from proofline._generated.models import CustomerReviewDetail
from proofline.outcomes import ReviewOutcome, outcome

from .fixtures import REVIEW, assessment, code_assessment, finding, review

HEAD = "a" * 40
URL = "https://proofline.sh/reviews/synthetic"


def ref(
    path: str = "app/main.py", start: int = 12, end: int | None = 14, **overrides: Any
) -> dict[str, Any]:
    return {
        "kind": "repository_file",
        "label": path,
        "provenance_status": "VERIFIED_REPOSITORY_READ",
        "commit_sha": HEAD,
        "repository_path": path,
        "start_line": start,
        "end_line": end,
        **overrides,
    }


def item(
    claim: str,
    severity: str = "SERIOUS",
    lifecycle: str = "NEW",
    refs: list[dict[str, Any]] | None = None,
    number: int = 0,
) -> dict[str, Any]:
    return {
        **finding(),
        "id": str(UUID(int=0x10 + number)),
        "claim": claim,
        "severity": severity,
        "risk_domain": "logic",
        "lifecycle_state": lifecycle,
        "evidence_refs": refs if refs is not None else [],
    }


def code_review(findings: list[dict[str, Any]], status: str = "COMPLETED") -> CustomerReviewDetail:
    code = {**code_assessment(status), "findings": findings}
    body = {
        **review(),
        "assessment_count": 0,
        "assessments": [],
        "code_assessment": code,
        "head_commit_sha": HEAD,
        "base_commit_sha": "b" * 40,
    }
    return CustomerReviewDetail.from_dict(body)


def env_review(findings: list[dict[str, Any]], **assessment_overrides: Any) -> CustomerReviewDetail:
    body = {**review(), "head_commit_sha": HEAD}
    body["assessments"] = [{**assessment(), "findings": findings, **assessment_overrides}]
    return CustomerReviewDetail.from_dict(body)


def render(result: ReviewOutcome | None, **kwargs: Any) -> ET.Element:
    assert result is not None
    document = review_junit(result, **kwargs)
    assert document.startswith("<?xml")
    return ET.fromstring(document)


def cases(root: ET.Element, suite: str) -> list[ET.Element]:
    found = [s for s in root.findall("testsuite") if s.get("name") == suite]
    assert len(found) == 1, [s.get("name") for s in root.findall("testsuite")]
    return found[0].findall("testcase")


def test_open_findings_fail_with_head_locations() -> None:
    detail = code_review(
        [
            item("Unchecked None on the refund path", refs=[ref(), ref()], number=1),
            item("Retry loop never backs off", severity="WARNING", number=2),
        ]
    )
    root = render(outcome(detail, URL, review_id=REVIEW))
    assert root.get("failures") == "2" and root.get("errors") == "0"
    first, second = cases(root, "Code")
    assert first.get("classname") == "proofline.logic"
    assert first.get("file") == "app/main.py" and first.get("line") == "12"
    failure = first.find("failure")
    assert failure is not None and failure.get("type") == "SERIOUS"
    assert failure.text is not None and failure.text.count("Location: app/main.py:12-14") == 1
    assert URL in failure.text
    assert second.find("failure") is not None and second.get("file") is None
    review_case = cases(root, "Proofline review")[0]
    assert review_case.find("error") is None


@pytest.mark.parametrize(
    "override",
    [
        {"commit_sha": "c" * 40},
        {"provenance_status": "UNVERIFIED"},
        {"repository_path": "../etc/passwd"},
        {"repository_path": "app/‮main.py"},
        {"start_line": 0},
        {"end_line": 3},
        {"kind": "log_excerpt"},
        {"companion_repository": "other/repo"},
    ],
)
def test_location_needs_a_verified_read_at_the_head(override: dict[str, Any]) -> None:
    detail = code_review([item("Claim", refs=[ref(**override)])])
    case = cases(render(outcome(detail, URL)), "Code")[0]
    assert case.get("file") is None and case.find("failure") is not None


def test_threshold_skips_lower_findings_and_resolved_ones_pass() -> None:
    detail = code_review(
        [
            item("Serious", "SERIOUS", number=1),
            item("Warning", "WARNING", number=2),
            item("Note", "NOTE", number=3),
            item("Fixed", "CRITICAL", lifecycle="RESOLVED", number=4),
        ]
    )
    result = outcome(detail, URL)
    default = {c.get("name"): c for c in cases(render(result), "Code")}
    assert default["Warning"].find("failure") is not None
    assert default["Note"].find("skipped") is not None
    assert (
        default["Fixed"].find("failure") is None and default["Fixed"].find("system-out") is not None
    )
    strict = {c.get("name"): c for c in cases(render(result, fail_on="SERIOUS"), "Code")}
    assert strict["Warning"].find("skipped") is not None
    assert strict["Serious"].find("failure") is not None
    noisy = render(result, fail_on="NOTE")
    assert noisy.get("failures") == "3" and noisy.get("skipped") == "0"


def test_an_incomplete_review_is_never_green() -> None:
    detail = env_review(
        [],
        status="INCOMPLETE",
        incompleteness_kind="ENVIRONMENT_UNREACHABLE",
        checks={
            "families": [
                {
                    "name": "iam",
                    "files": [],
                    "outcome": "UNRESOLVED",
                    "lifecycle": "GATING",
                    "unresolved_reason": "NEEDS_EVIDENCE",
                }
            ],
            "receipt_recorded": True,
            "status": "BLOCKED",
        },
    )
    result = outcome(detail, URL)
    assert result is not None and result.status == "INCOMPLETE"
    root = render(result)
    assert int(root.get("errors", "0")) >= 2
    gap = cases(root, "Synthetic environment")[0].find("error")
    assert gap is not None and "ENVIRONMENT_UNREACHABLE" in (gap.text or "")
    assert "Check iam: UNRESOLVED (GATING), NEEDS_EVIDENCE" in (gap.text or "")
    assert cases(root, "Proofline review")[0].find("error") is not None


def test_a_completed_review_without_findings_passes() -> None:
    root = render(outcome(env_review([]), URL))
    assert (root.get("tests"), root.get("failures"), root.get("errors")) == ("1", "0", "0")


def test_a_timed_out_wait_without_a_review_is_an_error() -> None:
    root = render(ReviewOutcome("TIMED_OUT", URL, reason="The wait deadline passed."))
    error = cases(root, "Proofline review")[0].find("error")
    assert error is not None and error.get("type") == "TIMED_OUT"
    assert error.get("message") == "The wait deadline passed."


def test_markup_and_control_characters_stay_well_formed() -> None:
    claim = 'Unescaped <script> & "quotes" in\x00 the\x1b claim'
    root = render(outcome(code_review([item(claim, number=1), item(claim, number=2)]), URL))
    first, second = cases(root, "Code")
    assert first.get("name") == 'Unescaped <script> & "quotes" in� the� claim'
    assert second.get("name", "").endswith(" #2")


def test_unknown_severity_and_threshold_are_refused() -> None:
    detail = code_review([item("Claim", severity="HIGH")])
    with pytest.raises(ProoflineError):
        review_junit(outcome(detail, URL) or ReviewOutcome("COMPLETED", URL))
    with pytest.raises(ValueError):
        review_junit(ReviewOutcome("COMPLETED", URL), fail_on="HIGH")  # type: ignore[arg-type]
