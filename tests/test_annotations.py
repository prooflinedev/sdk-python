from __future__ import annotations

from typing import Any

import pytest

from proofline import CustomerReviewDetail, ReviewOutcome, review_annotations
from proofline.outcomes import OutcomeStatus

from .fixtures import (
    ASSESSMENT,
    ORG,
    REPOSITORY,
    REVIEW,
    assessment,
    code_assessment,
    finding,
    review,
)

URL = f"https://example.test/proofline/orgs/by-id/{ORG}/reviews/{REVIEW}"


def _file(path: str | None, **lines: int | None) -> dict[str, Any]:
    return {
        "kind": "repository_file",
        "label": "source",
        "provenance_status": "VERIFIED_REPOSITORY_READ",
        "repository_path": path,
        **lines,
    }


def _code_review(**fields: Any) -> CustomerReviewDetail:
    return CustomerReviewDetail.from_dict(
        {
            **review(),
            "assessment_count": 0,
            "assessments": [],
            "code_assessment": {**code_assessment(), "findings": [{**finding(), **fields}]},
        }
    )


@pytest.mark.parametrize(
    ("severity", "command"),
    [
        ("CRITICAL", "error"),
        ("SERIOUS", "error"),
        ("HIGH", "error"),
        ("WARNING", "warning"),
        ("NOTE", "notice"),
        ("FUTURE", "warning"),
    ],
)
def test_code_finding_uses_first_local_file_and_line_range(severity: str, command: str) -> None:
    refs = [
        {**_file("other.py"), "kind": "companion_repository_file"},
        _file(None),
        _file("src/app.py", start_line=7, end_line=9),
        _file("later.py"),
    ]
    detail = _code_review(severity=severity, claim="Missing guard", evidence_refs=refs)
    result = review_annotations(ReviewOutcome("COMPLETED", URL, detail), ORG)
    assert result == [
        f"::{command} file=src/app.py,line=7,endLine=9,"
        f"title=Proofline {severity} SECURITY::Missing guard {URL}"
    ]


@pytest.mark.parametrize(
    ("refs", "location"),
    [
        ([], ""),
        ([_file(" ")], ""),
        ([_file("a.py")], "file=a.py,"),
        ([_file("a.py", start_line=None, end_line=3)], "file=a.py,"),
        ([_file("a.py", start_line=0)], "file=a.py,"),
        ([_file("a.py", start_line=3, end_line=2)], "file=a.py,line=3,"),
    ],
)
def test_missing_or_invalid_coordinates(refs: list[dict[str, Any]], location: str) -> None:
    outcome = ReviewOutcome("COMPLETED", URL, _code_review(evidence_refs=refs))
    [command] = review_annotations(outcome, ORG)
    assert command.startswith(f"::error {location}title=")


@pytest.mark.parametrize("status", ["INCOMPLETE", "FAILED", "STOPPED", "TIMED_OUT"])
def test_unfinished_outcome_ignores_retained_review(status: OutcomeStatus) -> None:
    assert review_annotations(ReviewOutcome(status, URL, _code_review()), ORG) == []


def test_no_review_or_no_findings() -> None:
    assert review_annotations(ReviewOutcome("COMPLETED", URL), ORG) == []
    empty = CustomerReviewDetail.from_dict(review())
    assert review_annotations(ReviewOutcome("COMPLETED", URL, empty), ORG) == []


def test_skips_incomplete_code_assessment_on_completed_environment_review() -> None:
    body = review()
    body["code_assessment"] = {**code_assessment("INCOMPLETE"), "findings": [finding()]}
    detail = CustomerReviewDetail.from_dict(body)
    assert review_annotations(ReviewOutcome("COMPLETED", URL, detail), ORG) == []


@pytest.mark.parametrize("url", [URL.replace(str(ORG), str(REPOSITORY)), URL + "/other"])
def test_omits_unrelated_review_link(url: str) -> None:
    outcome = ReviewOutcome("COMPLETED", url, _code_review(claim="Missing guard"))
    assert review_annotations(outcome, ORG) == [
        "::error title=Proofline HIGH SECURITY::Missing guard"
    ]


def test_escapes_properties_and_message_as_one_command() -> None:
    detail = _code_review(
        evidence_refs=[_file("src/a%2C,b:c\r\n.py")],
        risk_domain="x,y::z%\r\n",
        claim="100%: a,b\r\n::error::injected%0A",
    )
    [command] = review_annotations(ReviewOutcome("COMPLETED", URL, detail), ORG)
    assert len(command.splitlines()) == 1
    assert "file=src/a%252C%2Cb%3Ac%0D%0A.py," in command
    assert "x%2Cy%3A%3Az%25%0D%0A" in command
    assert "::100%25: a,b%0D%0A::error::injected%250A" in command


def test_mixed_review_preserves_assessment_and_finding_order() -> None:
    body = review()
    body["code_assessment"] = {**code_assessment(), "findings": [{**finding(), "claim": "Code"}]}
    body["assessments"][0]["findings"] = [
        {**finding(), "claim": "First"},
        {**finding(), "claim": "Second"},
    ]
    body["assessments"].append(
        {**assessment(), "id": str(ORG), "findings": [{**finding(), "claim": "Third"}]}
    )
    body["assessment_count"] = 2
    body["investigation_findings"] = [
        {
            "area": "iam",
            "assessment_id": str(ASSESSMENT),
            "citations": [],
            "title": "Access, denied",
            "detail": "Check\npermissions",
        }
    ]
    outcome = ReviewOutcome("COMPLETED", URL, CustomerReviewDetail.from_dict(body))
    commands = review_annotations(outcome, ORG)
    assert commands == [
        f"::error title=Proofline HIGH SECURITY::Code {URL}",
        f"::error title=Proofline HIGH SECURITY::First {URL}",
        f"::error title=Proofline HIGH SECURITY::Second {URL}",
        f"::error title=Proofline HIGH SECURITY::Third {URL}",
        f"::warning title=Access%2C denied::Check%0Apermissions {URL}",
    ]
