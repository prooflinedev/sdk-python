from __future__ import annotations

from typing import Any
from uuid import UUID

import pytest

from proofline import CustomerReviewDetail, review_markdown
from proofline.outcomes import AssessmentGap, CheckGap, ReviewOutcome
from proofline.outcomes import outcome as build_outcome

from .fixtures import ASSESSMENT, assessment, code_assessment, finding, review

URL = "https://proofline.sh/orgs/example/reviews/example"
HEAD = "a" * 40


def make_finding(index: int, **overrides: Any) -> dict[str, Any]:
    return {
        **finding(),
        "id": str(UUID(int=index)),
        "lifecycle_state": "NEW",
        **overrides,
    }


def detail(
    *,
    environment_findings: list[dict[str, Any]] | None = None,
    code_findings: list[dict[str, Any]] | None = None,
    status: str = "COMPLETED",
    environment: bool = True,
) -> CustomerReviewDetail:
    body = review(status)
    body["repository_name"] = "proofline/example"
    body["pull_request_number"] = 42
    body["head_commit_sha"] = HEAD
    if environment:
        body["assessments"] = [
            {
                **assessment(status),
                "environment_display_name": "Production",
                "findings": environment_findings or [],
            }
        ]
        body["assessment_count"] = 1
    else:
        body["assessments"] = []
        body["assessment_count"] = 0
    if code_findings is not None:
        body["code_assessment"] = {
            **code_assessment(status),
            "head_commit_sha": HEAD,
            "findings": code_findings,
        }
    return CustomerReviewDetail.from_dict(body)


def outcome(
    review_detail: CustomerReviewDetail | None,
    *,
    status: str = "COMPLETED",
    gaps: tuple[AssessmentGap, ...] = (),
    reason: str | None = None,
    url: str = URL,
) -> ReviewOutcome:
    return ReviewOutcome(status, url, review_detail, gaps, reason)


def test_completed_review_renders_metadata_and_a_safe_console_link() -> None:
    text = review_markdown(outcome(detail()))
    assert "## Proofline review" in text
    assert "**Status:**" in text and "COMPLETED" in text
    assert "**Repo:** proofline/example" in text
    assert "**PR:** #42" in text
    assert f"[View in Proofline]({URL})" in text
    assert "not complete" not in text


def test_groups_occurrences_by_server_fingerprint_across_code_and_environment() -> None:
    code = make_finding(1, severity="SERIOUS", claim="Same issue", finding_fingerprint="fp-1")
    environment = make_finding(
        2, severity="WARNING", claim="Same issue", finding_fingerprint="fp-1"
    )
    text = review_markdown(
        outcome(detail(environment_findings=[environment], code_findings=[code]))
    )
    assert "### Findings (1)" in text
    assert "SERIOUS" in text
    assert "**Sources:** Code, Production" in text
    assert text.count("**Claim:** Same issue") == 1


def test_occurrences_without_a_server_fingerprint_are_not_deduplicated() -> None:
    first = make_finding(1, claim="Same wording")
    second = make_finding(2, claim="Same wording")
    text = review_markdown(outcome(detail(environment_findings=[first, second])))
    assert "### Findings (2)" in text
    assert text.count("**Claim:** Same wording") == 2


def test_only_verified_locations_on_the_reviewed_head_are_rendered() -> None:
    refs = [
        {
            "kind": "repository_file",
            "label": "src/auth.py:12-14",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "commit_sha": HEAD,
            "repository_path": "src/auth.py",
            "start_line": 12,
            "end_line": 14,
        },
        {
            "kind": "repository_file",
            "label": "src/stale.py:2",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "commit_sha": "b" * 40,
            "repository_path": "src/stale.py",
            "start_line": 2,
        },
        {
            "kind": "repository_file",
            "label": "vendor/other.py:3",
            "provenance_status": "VERIFIED_REPOSITORY_READ",
            "commit_sha": HEAD,
            "companion_repository": "vendor/other",
            "repository_path": "vendor/other.py",
            "start_line": 3,
        },
        {
            "kind": "repository_file",
            "label": "src/unverified.py:4",
            "provenance_status": "LEGACY_UNSTRUCTURED",
            "commit_sha": HEAD,
            "repository_path": "src/unverified.py",
            "start_line": 4,
        },
    ]
    item = make_finding(1, evidence_refs=refs)
    text = review_markdown(outcome(detail(environment_findings=[item])))
    assert "**Locations:** src/auth.py:12-14" in text
    assert "src/stale.py" not in text
    assert "vendor/other.py" not in text
    assert "src/unverified.py" not in text


def test_withheld_findings_are_counted_but_never_disclosed_or_called_empty() -> None:
    item = make_finding(
        1,
        risk_domain="[withheld: environment value]",
        claim="secret-finding-canary",
        impact="secret-impact-canary",
        remediation="secret-remediation-canary",
    )
    text = review_markdown(outcome(detail(environment_findings=[item])))
    assert "secret-finding-canary" not in text
    assert "secret-impact-canary" not in text
    assert "secret-remediation-canary" not in text
    assert "No open findings were recorded." not in text
    assert "1 finding withheld because it references an environment value." in text


def test_incomplete_review_discloses_gaps_and_never_reads_as_clean() -> None:
    gap = AssessmentGap(
        ASSESSMENT,
        "INCOMPLETE",
        ("CHECKS_UNRESOLVED",),
        checks=(CheckGap("integration tests", "UNRESOLVED", "GATING"),),
    )
    text = review_markdown(
        outcome(
            detail(status="INCOMPLETE"),
            status="INCOMPLETE",
            gaps=(gap,),
            reason="Checks pending.",
        )
    )
    assert "This review is not complete" in text
    assert "not evidence that the change carries no risk" in text
    assert "### Coverage gaps" in text
    assert "CHECKS_UNRESOLVED" in text
    assert "Production" in text
    assert "integration tests" in text
    assert "No open findings were recorded." not in text
    assert "> Checks pending." in text


def test_incomplete_code_assessment_is_not_hidden_by_completed_environment_checks() -> None:
    body = review("COMPLETED")
    body["assessments"] = [assessment("COMPLETED")]
    body["assessment_count"] = 1
    body["code_assessment"] = {
        **code_assessment("INCOMPLETE"),
        "reason_codes": ["MODEL_ANSWER_WITHHELD"],
    }
    review_detail = CustomerReviewDetail.from_dict(body)
    text = review_markdown(outcome(review_detail))
    assert "Code assessment" in text
    assert "INCOMPLETE" in text
    assert "MODEL_ANSWER_WITHHELD" in text
    assert "This review is not complete" in text
    assert "No open findings were recorded." not in text


def test_untrusted_finding_text_cannot_add_markup_links_mentions_or_bidi_controls() -> None:
    claim = "ping @octocat https://evil.example www.evil.example <img src=x>\n- item\u202e"
    item = make_finding(1, claim=claim)
    text = review_markdown(outcome(detail(environment_findings=[item])))
    assert "&#64;octocat" in text
    assert "https&#58;//evil.example" in text
    assert "www&#46;evil.example" in text
    assert "&lt;img" in text
    assert "img src=x&gt; - item" in text
    assert "\u202e" not in text
    assert "\ufffd" in text


@pytest.mark.parametrize(
    "url",
    [
        "javascript:alert(1)",
        "https://trusted.example@evil.example/path",
        r"https://proofline.sh\evil.example/path",
        "https://proofline.sh/path\u202e",
    ],
)
def test_unsafe_review_urls_are_not_linked(url: str) -> None:
    text = review_markdown(outcome(detail(), url=url))
    assert "[View in Proofline]" not in text


@pytest.mark.parametrize(
    "claim",
    ["- list item", "+ list item", "1. ordered item", "2) ordered item", "---"],
)
def test_claims_cannot_start_markdown_blocks(claim: str) -> None:
    item = make_finding(1, claim=claim)
    text = review_markdown(outcome(detail(environment_findings=[item])))
    if claim[0].isdigit():
        assert f"**Claim:** {claim[0]}\\{claim[1:]}" in text
    else:
        assert f"**Claim:** \\{claim}" in text


def test_finding_list_is_sorted_and_bounded() -> None:
    items = [
        make_finding(1, severity="WARNING", claim="warning"),
        make_finding(2, severity="SERIOUS", claim="serious"),
        make_finding(3, severity="CRITICAL", claim="critical"),
    ]
    text = review_markdown(outcome(detail(environment_findings=items)), max_findings=2)
    assert "### Findings (3)" in text
    assert text.index("**Claim:** critical") < text.index("**Claim:** serious")
    assert "**Claim:** warning" not in text
    assert "1 more finding not shown." in text


def test_resolved_findings_are_omitted_by_default_and_can_be_included() -> None:
    item = make_finding(1, lifecycle_state="RESOLVED", claim="already fixed")
    review_detail = detail(environment_findings=[item])
    default = review_markdown(outcome(review_detail))
    included = review_markdown(outcome(review_detail), include_resolved=True)
    assert "already fixed" not in default
    assert "1 resolved finding omitted." in default
    assert "already fixed" in included


def test_remediation_can_be_omitted() -> None:
    item = make_finding(1, remediation="Use a constant-time comparison.")
    review_detail = detail(environment_findings=[item])
    assert "constant-time comparison" in review_markdown(outcome(review_detail))
    assert "constant-time comparison" not in review_markdown(
        outcome(review_detail), include_remediation=False
    )


def test_untrusted_text_is_bounded() -> None:
    item = make_finding(1, claim="x" * 600)
    text = review_markdown(outcome(detail(environment_findings=[item])))
    assert "x" * 499 + "…" in text
    assert "x" * 500 not in text


def test_code_only_review_includes_code_findings() -> None:
    item = make_finding(1, claim="code-only issue")
    review_detail = detail(environment=False, code_findings=[item])
    text = review_markdown(outcome(review_detail))
    assert "code-only issue" in text
    assert "**Sources:** Code" in text


def test_missing_code_assessment_is_not_reported_as_a_clean_review() -> None:
    review_detail = detail(environment=False)
    text = review_markdown(outcome(review_detail))
    assert "**Code assessment:** unavailable." in text
    assert "This review is not complete" in text
    assert "No open findings were recorded." not in text


def test_code_only_incomplete_assessment_gap_is_not_duplicated() -> None:
    review_detail = detail(environment=False, code_findings=[], status="INCOMPLETE")
    result = build_outcome(review_detail, URL)
    assert result is not None
    text = review_markdown(result)
    assert text.count("**Code assessment:**") == 1
    assert "CODE_ASSESSMENT_STATE_UNAVAILABLE" in text
    assert "No open findings were recorded." not in text


def test_missing_environment_assessment_is_disclosed_even_without_outcome_gaps() -> None:
    body = review("COMPLETED")
    body["assessment_count"] = 2
    body["assessments"] = [assessment("COMPLETED")]
    review_detail = CustomerReviewDetail.from_dict(body)
    text = review_markdown(outcome(review_detail))
    assert "expected 2 environment assessment(s), received 1" in text
    assert "This review is not complete" in text
    assert "No open findings were recorded." not in text


def test_empty_completed_review_can_safely_report_no_findings() -> None:
    text = review_markdown(outcome(detail()))
    assert "No open findings were recorded." in text


@pytest.mark.parametrize("value", [0, 501, True, 2.0])
def test_max_findings_must_be_an_integer_from_one_to_500(value: object) -> None:
    with pytest.raises(ValueError):
        review_markdown(outcome(detail()), max_findings=value)  # type: ignore[arg-type]


@pytest.mark.parametrize("value", [1, None, "yes"])
def test_boolean_options_are_strictly_typed(value: object) -> None:
    with pytest.raises(TypeError):
        review_markdown(outcome(detail()), include_resolved=value)  # type: ignore[arg-type]


def test_invalid_outcome_or_review_type_is_rejected() -> None:
    with pytest.raises(TypeError):
        review_markdown("COMPLETED")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        review_markdown(ReviewOutcome("COMPLETED", URL, object()))  # type: ignore[arg-type]
