"""GitHub Actions annotations for completed Proofline reviews."""

from __future__ import annotations

from uuid import UUID

from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_finding import CustomerFinding
from .client import _review_url
from .outcomes import ReviewOutcome

_LEVELS = {"CRITICAL": "error", "SERIOUS": "error", "HIGH": "error", "NOTE": "notice"}


def _escape_data(value: str) -> str:
    return value.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")


def _escape_property(value: str) -> str:
    return _escape_data(value).replace(":", "%3A").replace(",", "%2C")


def _location(finding: CustomerFinding) -> list[str]:
    for ref in finding.evidence_refs:
        if ref.kind != "repository_file":
            continue
        path = ref.repository_path
        if not isinstance(path, str) or not path.strip():
            continue
        properties = [f"file={_escape_property(path)}"]
        start = ref.start_line
        if type(start) is int and start > 0:
            properties.append(f"line={start}")
            end = ref.end_line
            if type(end) is int and end > start:
                properties.append(f"endLine={end}")
        return properties
    return []


def _annotation(level: str, title: str, message: str, *location: str) -> str:
    properties = ",".join((*location, f"title={_escape_property(title)}"))
    return f"::{level} {properties}::{_escape_data(message)}"


def review_annotations(outcome: ReviewOutcome, organization_id: UUID) -> list[str]:
    """Return GitHub Actions commands for a completed review, in recorded finding order.

    Include the review link only when it matches the organization and review IDs.
    The caller decides whether to print the commands and how to set the job status.
    """
    review = outcome.review
    if outcome.status != "COMPLETED" or review is None:
        return []

    link = ""
    if outcome.review_url.endswith(_review_url("", organization_id, review.id)):
        link = f" {outcome.review_url}"

    findings: list[CustomerFinding] = []
    code = review.code_assessment
    if isinstance(code, CustomerCodeAssessment) and code.status == "COMPLETED":
        findings.extend(code.findings)
    for assessment in review.assessments:
        if assessment.status == "COMPLETED":
            findings.extend(assessment.findings)

    commands = [
        _annotation(
            _LEVELS.get(finding.severity.upper(), "warning"),
            f"Proofline {finding.severity} {finding.risk_domain}",
            finding.claim + link,
            *_location(finding),
        )
        for finding in findings
    ]
    if isinstance(review.investigation_findings, list):
        commands.extend(
            _annotation("warning", item.title, item.detail + link)
            for item in review.investigation_findings
        )
    return commands
