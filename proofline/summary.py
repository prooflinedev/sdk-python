"""Render a review outcome as Markdown for a CI job summary or a comment."""

from __future__ import annotations

from collections.abc import Iterable

from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_finding import CustomerFinding
from .outcomes import ReviewOutcome, text

_WITHHELD_MARKER = "[withheld: environment value]"
_SEVERITY_ORDER = {"SERIOUS": 0, "CRITICAL": 0, "HIGH": 0, "WARNING": 1, "MEDIUM": 1}
_MAX_CELL = 200
_NOT_EVIDENCE = (
    "This review is not complete, so the findings below may not be all of them. "
    "A missing finding is not evidence that the change carries no risk."
)


def _cell(value: object, limit: int = _MAX_CELL) -> str:
    """Make reviewer or repository text inert inside one Markdown table cell."""
    raw = value if isinstance(value, str) else ""
    raw = " ".join(raw.split())
    if len(raw) > limit:
        raw = raw[: limit - 1].rstrip() + "…"
    escaped = (
        raw.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\\", "\\\\")
        .replace("|", "\\|")
        .replace("`", "\\`")
        .replace("*", "\\*")
        .replace("_", "\\_")
        .replace("[", "\\[")
        .replace("]", "\\]")
        # An @ written as an entity renders as @ without notifying anyone.
        .replace("@", "&#64;")
    )
    return escaped or "—"


def _location(finding: CustomerFinding) -> str:
    refs = finding.evidence_refs if isinstance(finding.evidence_refs, list) else []
    for ref in refs:
        path = text(getattr(ref, "repository_path", None))
        if path is None:
            continue
        line = getattr(ref, "start_line", None)
        if type(line) is int and line > 0:
            return f"{path}:{line}"
        return path
    return ""


def _findings(outcome: ReviewOutcome) -> list[CustomerFinding]:
    review = outcome.review
    if review is None:
        return []
    found: list[CustomerFinding] = []
    for assessment in review.assessments:
        found.extend(assessment.findings)
    code = review.code_assessment
    if not review.assessments and isinstance(code, CustomerCodeAssessment):
        found.extend(code.findings)
    return found


def _sort_key(finding: CustomerFinding) -> tuple[int, str, str]:
    return (
        _SEVERITY_ORDER.get(str(finding.severity).upper(), 2),
        _location(finding),
        str(finding.id),
    )


def _gap_rows(outcome: ReviewOutcome) -> Iterable[str]:
    for gap in outcome.gaps:
        assessment = str(gap.assessment_id) if gap.assessment_id is not None else "review"
        reasons = ", ".join(gap.reason_codes) or "—"
        unresolved = ", ".join(check.name for check in gap.checks)
        yield (
            f"| {_cell(assessment)} | {_cell(gap.status)} | {_cell(reasons)} "
            f"| {_cell(unresolved)} |"
        )


def review_markdown(
    outcome: ReviewOutcome,
    *,
    include_resolved: bool = False,
    max_findings: int = 25,
) -> str:
    """Render ``outcome`` as GitHub-flavoured Markdown.

    The result suits ``$GITHUB_STEP_SUMMARY`` or a pull request comment. Every
    piece of reviewer or repository text is escaped so it cannot add links,
    HTML or ``@`` mentions. Resolved findings are left out unless
    ``include_resolved`` is true. At most ``max_findings`` findings are listed
    (1 to 1000), most severe first, and the rest are counted. The summary never
    describes an incomplete review as having no findings.
    """
    if not isinstance(outcome, ReviewOutcome):
        raise TypeError("outcome must be a ReviewOutcome.")
    if type(include_resolved) is not bool:
        raise TypeError("include_resolved must be a bool.")
    if type(max_findings) is not int or not 1 <= max_findings <= 1000:
        raise ValueError("max_findings must be an integer from 1 to 1000.")

    lines = [f"## Proofline review: {_cell(outcome.status, 40)}", ""]
    url = text(outcome.review_url)
    if url is not None and url.startswith("https://"):
        lines += [f"[Open the review]({url.replace(')', '%29').replace(' ', '%20')})", ""]
    if outcome.reason:
        lines += [f"> {_cell(outcome.reason, 500)}", ""]
    complete = outcome.status == "COMPLETED" and not outcome.gaps
    if not complete:
        lines += [_NOT_EVIDENCE, ""]

    if outcome.gaps:
        lines += [
            "### Gaps",
            "",
            "| Assessment | Status | Reasons | Unresolved checks |",
            "| --- | --- | --- | --- |",
            *_gap_rows(outcome),
            "",
        ]

    withheld = 0
    listed: list[CustomerFinding] = []
    for finding in _findings(outcome):
        if finding.risk_domain == _WITHHELD_MARKER:
            withheld += 1
        elif include_resolved or str(finding.lifecycle_state).upper() != "RESOLVED":
            listed.append(finding)
    listed.sort(key=_sort_key)

    lines += ["### Findings", ""]
    if not listed:
        lines.append(
            "No open findings were recorded." if complete else "No findings are available yet."
        )
    else:
        lines += [
            "| Severity | Domain | Location | Claim |",
            "| --- | --- | --- | --- |",
        ]
        for finding in listed[:max_findings]:
            location = _location(finding)
            lines.append(
                f"| {_cell(finding.severity, 40)} | {_cell(finding.risk_domain, 60)} "
                f"| {_cell(location)} "
                f"| {_cell(finding.claim)} |"
            )
        hidden = len(listed) - max_findings
        if hidden > 0:
            lines += ["", f"{hidden} more finding{'s' if hidden != 1 else ''} not shown."]
    if withheld:
        lines += [
            "",
            f"{withheld} finding{'s' if withheld != 1 else ''} withheld because "
            f"{'they reference' if withheld != 1 else 'it references'} an environment value.",
        ]
    return "\n".join(lines) + "\n"
