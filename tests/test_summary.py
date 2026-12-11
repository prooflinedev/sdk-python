from __future__ import annotations

from typing import Any
from uuid import UUID

import pytest

from proofline import CustomerReviewDetail, review_markdown
from proofline.outcomes import AssessmentGap, CheckGap, ReviewOutcome

from .fixtures import ASSESSMENT, assessment, code_assessment, finding, review

URL = "https://proofline.sh/reviews/synthetic-review"


def detail(findings: list[dict[str, Any]], *, code_only: bool = False) -> CustomerReviewDetail:
    body = review()
    if code_only:
        body["assessments"] = []
        body["assessment_count"] = 0
        body["code_assessment"] = {**code_assessment(), "findings": findings}
    else:
        body["assessments"] = [{**assessment(), "findings": findings}]
    return CustomerReviewDetail.from_dict(body)


def make(index: int, **overrides: Any) -> dict[str, Any]:
    return {**finding(), "id": str(UUID(int=index)), **overrides}


def located(path: str, line: int | None = None) -> list[dict[str, Any]]:
    return [
        {
            "kind": "REPOSITORY_FILE",
            "label": path,
            "provenance_status": "RECORDED",
            "repository_path": path,
            "start_line": line,
        }
    ]


def test_completed_review_without_findings_says_so_once() -> None:
    text = review_markdown(ReviewOutcome("COMPLETED", URL, detail([])))
    assert text.startswith("## Proofline review: COMPLETED\n")
    assert f"[Open the review]({URL})" in text
    assert "No open findings were recorded." in text
    assert "not evidence" not in text
    assert "### Gaps" not in text


def test_incomplete_review_never_reads_as_no_findings() -> None:
    gap = AssessmentGap(
        ASSESSMENT,
        "INCOMPLETE",
        ("CHECKS_UNRESOLVED",),
        checks=(CheckGap("network", "UNRESOLVED", "GATING"),),
    )
    text = review_markdown(ReviewOutcome("INCOMPLETE", URL, detail([]), (gap,), "Checks pending."))
    assert "No open findings were recorded." not in text
    assert "No findings are available yet." in text
    assert "not evidence that the change carries no risk" in text
    assert "> Checks pending." in text
    assert f"| {ASSESSMENT} | INCOMPLETE | CHECKS\\_UNRESOLVED | network |" in text


def test_review_without_detail_still_renders() -> None:
    text = review_markdown(ReviewOutcome("TIMED_OUT", URL, None, (), "No review result."))
    assert "## Proofline review: TIMED\\_OUT" in text
    assert "No findings are available yet." in text


def test_findings_sort_by_severity_then_location() -> None:
    findings = [
        make(1, severity="WARNING", claim="warning claim", evidence_refs=located("a.py", 3)),
        make(2, severity="SERIOUS", claim="serious b", evidence_refs=located("b.py", 9)),
        make(3, severity="SERIOUS", claim="serious a", evidence_refs=located("a.py", 1)),
    ]
    text = review_markdown(ReviewOutcome("COMPLETED", URL, detail(findings)))
    order = [text.index(claim) for claim in ("serious a", "serious b", "warning claim")]
    assert order == sorted(order)
    assert "| SERIOUS | SECURITY | a.py:1 | serious a |" in text


def test_resolved_findings_are_opt_in() -> None:
    findings = [make(1, claim="fixed already", lifecycle_state="RESOLVED")]
    outcome = ReviewOutcome("COMPLETED", URL, detail(findings))
    assert "fixed already" not in review_markdown(outcome)
    assert "fixed already" in review_markdown(outcome, include_resolved=True)


def test_withheld_findings_are_counted_not_shown() -> None:
    findings = [
        make(1, risk_domain="[withheld: environment value]", claim="secret detail"),
        make(2, claim="visible claim"),
    ]
    text = review_markdown(ReviewOutcome("COMPLETED", URL, detail(findings)))
    assert "secret detail" not in text
    assert "visible claim" in text
    assert "1 finding withheld because it references an environment value." in text


def test_code_only_review_lists_code_findings() -> None:
    text = review_markdown(
        ReviewOutcome("COMPLETED", URL, detail([make(1, claim="code claim")], code_only=True))
    )
    assert "code claim" in text


def test_long_lists_are_truncated_with_a_count() -> None:
    findings = [make(index, claim=f"claim {index:02d}") for index in range(1, 6)]
    text = review_markdown(ReviewOutcome("COMPLETED", URL, detail(findings)), max_findings=2)
    assert text.count("| HIGH |") == 2
    assert "3 more findings not shown." in text


@pytest.mark.parametrize(
    ("claim", "absent", "present"),
    [
        ("ping @octocat now", "@octocat", "&#64;octocat"),
        ("a | b", " a | b ", "a \\| b"),
        ("<img src=x onerror=alert(1)>", "<img", "&lt;img"),
        ("[click](https://evil.example)", "[click](", "\\[click\\]"),
        ("line one\nline two", "one\nline", "line one line two"),
    ],
)
def test_reviewer_text_cannot_escape_its_cell(claim: str, absent: str, present: str) -> None:
    text = review_markdown(ReviewOutcome("COMPLETED", URL, detail([make(1, claim=claim)])))
    assert absent not in text
    assert present in text


def test_long_claims_are_shortened() -> None:
    text = review_markdown(ReviewOutcome("COMPLETED", URL, detail([make(1, claim="x" * 500)])))
    assert "x" * 199 + "…" in text
    assert "x" * 200 not in text


def test_only_https_review_links_are_rendered() -> None:
    text = review_markdown(ReviewOutcome("COMPLETED", "javascript:alert(1)", detail([])))
    assert "Open the review" not in text


@pytest.mark.parametrize("value", [0, 1001, True, 2.0])
def test_max_findings_is_bounded(value: object) -> None:
    with pytest.raises(ValueError):
        review_markdown(ReviewOutcome("COMPLETED", URL, detail([])), max_findings=value)  # type: ignore[arg-type]


def test_arguments_are_type_checked() -> None:
    with pytest.raises(TypeError):
        review_markdown("COMPLETED")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        review_markdown(ReviewOutcome("COMPLETED", URL), include_resolved=1)  # type: ignore[arg-type]
