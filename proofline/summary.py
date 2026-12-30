"""Render a review outcome as safe Markdown for CI summaries and comments."""

from __future__ import annotations

import re
from collections import Counter
from dataclasses import dataclass
from urllib.parse import quote, urlsplit

from ._generated.models.customer_assessment import CustomerAssessment
from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_evidence_ref import CustomerEvidenceRef
from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.types import Unset
from .outcomes import AssessmentGap, ReviewOutcome

_WITHHELD_MARKER = "[withheld: environment value]"
_MAX_TEXT = 500
_SEVERITY_ORDER = {
    "CRITICAL": 0,
    "SERIOUS": 1,
    "HIGH": 1,
    "WARNING": 2,
    "MEDIUM": 2,
    "NOTE": 3,
    "LOW": 4,
}
_BIDI_CONTROLS = frozenset(
    (
        0x061C,
        0x200E,
        0x200F,
        *range(0x202A, 0x202F),
        *range(0x2066, 0x206A),
    )
)
_MARKDOWN_ESCAPES = {
    "\\": "\\\\",
    "`": "\\`",
    "*": "\\*",
    "_": "\\_",
    "[": "\\[",
    "]": "\\]",
    "#": "\\#",
    "~": "\\~",
    "|": "\\|",
    "<": "&lt;",
    ">": "&gt;",
    "&": "&amp;",
    "@": "&#64;",
}


@dataclass(frozen=True)
class _Occurrence:
    source: str
    finding: CustomerFinding


@dataclass(frozen=True)
class _FindingGroup:
    occurrences: tuple[_Occurrence, ...]


def _plain(value: str, limit: int = _MAX_TEXT) -> str:
    """Collapse untrusted text to one line and neutralize terminal controls."""
    output: list[str] = []
    for character in value:
        code = ord(character)
        if character in "\r\n\t":
            output.append(" ")
        elif code <= 0x1F or 0x7F <= code <= 0x9F or code in _BIDI_CONTROLS:
            output.append("\ufffd")
        else:
            output.append(character)
    normalized = " ".join("".join(output).split())
    return normalized if len(normalized) <= limit else normalized[: limit - 1].rstrip() + "…"


def _escape_text(value: str, limit: int = _MAX_TEXT) -> str:
    escaped = "".join(_MARKDOWN_ESCAPES.get(char, char) for char in _plain(value, limit))
    escaped = re.sub(r"\b(https?)://", r"\1&#58;//", escaped, flags=re.IGNORECASE)
    return re.sub(r"\bwww\.", "www&#46;", escaped, flags=re.IGNORECASE)


def _block_start(value: str, limit: int = _MAX_TEXT) -> str:
    """Prevent untrusted prose from becoming a Markdown list or rule."""
    escaped = _escape_text(value, limit)
    if escaped.startswith(("-", "+")):
        return "\\" + escaped
    match = re.match(r"^(\d{1,9})([.)])(?=\s|$)", escaped)
    if match:
        return escaped[: match.start(2)] + "\\" + escaped[match.start(2) :]
    return escaped


def _code_span(value: str) -> str:
    normalized = _plain(value)
    longest = max((len(match.group(0)) for match in re.finditer(r"`+", normalized)), default=0)
    fence = "`" * (longest + 1)
    if normalized.startswith("`") or normalized.endswith("`"):
        return f"{fence} {normalized} {fence}"
    return f"{fence}{normalized}{fence}"


def _safe_url(value: object) -> str | None:
    if not isinstance(value, str) or not value or len(value) > 2048:
        return None
    if any(
        character.isspace()
        or ord(character) < 0x20
        or 0x7F <= ord(character) <= 0x9F
        or ord(character) in _BIDI_CONTROLS
        or character == "\\"
        for character in value
    ):
        return None
    try:
        parsed = urlsplit(value)
        if (
            parsed.scheme.lower() not in ("http", "https")
            or not parsed.hostname
            or not parsed.hostname.isascii()
            or parsed.username is not None
            or parsed.password is not None
        ):
            return None
        _ = parsed.port
    except ValueError:
        return None
    return quote(value, safe=":/?#@!$&'*,;=%-._~")


def _source_findings(review: object) -> list[tuple[str, list[CustomerFinding]]]:
    sources: list[tuple[str, list[CustomerFinding]]] = []
    code = getattr(review, "code_assessment", None)
    if isinstance(code, CustomerCodeAssessment) and isinstance(code.findings, list):
        sources.append(("Code", code.findings))
    assessments = getattr(review, "assessments", ())
    if isinstance(assessments, list):
        for assessment in assessments:
            if not isinstance(assessment, CustomerAssessment) or not isinstance(
                assessment.findings, list
            ):
                continue
            label = _plain(assessment.environment_display_name) or str(assessment.id)
            sources.append((label, assessment.findings))
    return sources


def _group_findings(
    review: object, *, include_resolved: bool
) -> tuple[list[_FindingGroup], int, int]:
    groups: list[list[_Occurrence]] = []
    by_fingerprint: dict[str, int] = {}
    withheld = 0
    resolved = 0

    for source, findings in _source_findings(review):
        for finding in findings:
            if not isinstance(finding, CustomerFinding):
                continue
            if finding.risk_domain == _WITHHELD_MARKER:
                withheld += 1
                continue
            if not include_resolved and finding.lifecycle_state.upper() == "RESOLVED":
                resolved += 1
                continue

            fingerprint = (
                finding.finding_fingerprint
                if isinstance(finding.finding_fingerprint, str) and finding.finding_fingerprint
                else None
            )
            occurrence = _Occurrence(source, finding)
            group_index = by_fingerprint.get(fingerprint) if fingerprint is not None else None
            if group_index is None:
                group_index = len(groups)
                groups.append([occurrence])
                if fingerprint is not None:
                    by_fingerprint[fingerprint] = group_index
            else:
                groups[group_index].append(occurrence)

    return [_FindingGroup(tuple(group)) for group in groups], withheld, resolved


def _severity(group: _FindingGroup) -> str:
    candidates = [occurrence.finding.severity for occurrence in group.occurrences]
    return min(candidates, key=lambda value: _SEVERITY_ORDER.get(value.upper(), 99))


def _verified_locations(finding: CustomerFinding, head_sha: str | None) -> list[str]:
    if head_sha is None:
        return []
    locations: list[str] = []
    seen: set[str] = set()
    for reference in finding.evidence_refs:
        if not isinstance(reference, CustomerEvidenceRef):
            continue
        if (
            reference.kind != "repository_file"
            or reference.provenance_status != "VERIFIED_REPOSITORY_READ"
            or not isinstance(reference.commit_sha, str)
            or reference.commit_sha.casefold() != head_sha.casefold()
            or not isinstance(reference.repository_path, str)
            or not reference.repository_path
        ):
            continue
        companion = reference.companion_repository
        if companion is not None and not isinstance(companion, Unset):
            continue
        start = reference.start_line
        if type(start) is not int or start < 1:
            continue
        end = reference.end_line
        if end is None or isinstance(end, Unset):
            end = start
        if type(end) is not int or end < start:
            continue
        line_range = str(start) if end == start else f"{start}-{end}"
        location = f"{_plain(reference.repository_path)}:{line_range}"
        if location not in seen:
            seen.add(location)
            locations.append(location)
    return locations


def _group_locations(group: _FindingGroup, head_sha: str | None) -> list[str]:
    locations: list[str] = []
    seen: set[str] = set()
    for occurrence in group.occurrences:
        for location in _verified_locations(occurrence.finding, head_sha):
            if location not in seen:
                seen.add(location)
                locations.append(location)
    return locations


def _sort_key(item: tuple[int, _FindingGroup], head_sha: str | None) -> tuple[int, str, int]:
    index, group = item
    severity = _severity(group)
    locations = _group_locations(group, head_sha)
    return (
        _SEVERITY_ORDER.get(severity.upper(), 99),
        locations[0].casefold() if locations else "",
        index,
    )


def _code_assessment_gap_lines(
    review: CustomerReviewDetail, existing_gaps: tuple[AssessmentGap, ...]
) -> list[str]:
    code = review.code_assessment
    if not isinstance(code, CustomerCodeAssessment):
        unavailable_is_reported = any(
            "CODE_ASSESSMENT_UNAVAILABLE" in gap.reason_codes for gap in existing_gaps
        )
        if review.assessment_count == 0 and not review.assessments and not unavailable_is_reported:
            return ["- **Code assessment:** unavailable."]
        return []
    if any(gap.assessment_id == code.id for gap in existing_gaps):
        return []
    status_value = getattr(code.status, "value", code.status)
    status = status_value if isinstance(status_value, str) else str(status_value)
    reasons = (
        [reason for reason in code.reason_codes if isinstance(reason, str) and reason]
        if isinstance(code.reason_codes, list)
        else []
    )
    if isinstance(code.incompleteness_kind, str) and code.incompleteness_kind:
        reasons.append(code.incompleteness_kind)
    if status == "COMPLETED" and not reasons:
        return []
    line = f"- **Code assessment:** {_code_span(status)}"
    if reasons:
        line += " · reasons: " + ", ".join(_code_span(reason) for reason in reasons)
    return [line]


def _coverage_gap_lines(
    gaps: tuple[AssessmentGap, ...], review: CustomerReviewDetail | None
) -> list[str]:
    labels: dict[object, str] = {}
    if review is not None:
        code = review.code_assessment
        if isinstance(code, CustomerCodeAssessment):
            labels[code.id] = "Code assessment"
        for assessment in review.assessments:
            if isinstance(assessment, CustomerAssessment):
                labels[assessment.id] = _plain(assessment.environment_display_name) or str(
                    assessment.id
                )
    lines: list[str] = []
    if review is not None and review.assessment_count != len(review.assessments):
        lines.append(
            f"- **Review:** expected {review.assessment_count} environment assessment(s), "
            f"received {len(review.assessments)}."
        )
    for gap in gaps:
        if "CODE_ASSESSMENT_UNAVAILABLE" in gap.reason_codes:
            label = "Code assessment"
        elif gap.assessment_id is not None:
            label = labels.get(gap.assessment_id, str(gap.assessment_id))
        else:
            label = "Review"
        reasons = list(gap.reason_codes)
        if gap.incompleteness_kind:
            reasons.append(gap.incompleteness_kind)
        if gap.release_evidence_gap:
            reasons.append(gap.release_evidence_gap)
        parts = [f"**{_escape_text(label)}:** {_code_span(gap.status)}"]
        if reasons:
            parts.append("reasons: " + ", ".join(_code_span(reason) for reason in reasons))
        if gap.checks:
            checks = ", ".join(
                f"{_escape_text(check.name)} ({_code_span(check.outcome)})" for check in gap.checks
            )
            parts.append("unresolved checks: " + checks)
        lines.append("- " + " · ".join(parts))
    return lines


def _render_group(
    group: _FindingGroup,
    head_sha: str | None,
    *,
    include_remediation: bool,
) -> str:
    primary = group.occurrences[0].finding
    sources: list[str] = []
    for occurrence in group.occurrences:
        if occurrence.source not in sources:
            sources.append(occurrence.source)

    lines = [
        f"#### {_code_span(_severity(group))} · {_escape_text(primary.risk_domain)}",
        "**Sources:** " + ", ".join(_escape_text(source) for source in sources),
    ]
    if primary.lifecycle_state:
        lines.append(f"**Lifecycle:** {_code_span(primary.lifecycle_state)}")
    locations = _group_locations(group, head_sha)
    if locations:
        lines.append("**Locations:** " + ", ".join(_escape_text(item) for item in locations))
    if primary.claim.strip():
        lines.append("**Claim:** " + _block_start(primary.claim))
    if primary.impact.strip():
        lines.append("**Impact:** " + _block_start(primary.impact))
    if include_remediation and isinstance(primary.remediation, str) and primary.remediation.strip():
        lines.append("**Remediation:** " + _block_start(primary.remediation))
    return "\n".join(lines)


def review_markdown(
    outcome: ReviewOutcome,
    *,
    include_resolved: bool = False,
    include_remediation: bool = True,
    max_findings: int = 50,
) -> str:
    """Render a review outcome as safe GitHub-flavored Markdown.

    The result is suitable for a pull request comment or CI job summary. Finding
    occurrences with the same supplied fingerprint are grouped; no fingerprint
    is invented when the server did not record one. Only repository locations
    verified against the reviewed head are shown. Untrusted text is flattened
    and escaped so it cannot add Markdown, HTML, links, mentions, or bidi tricks.

    Resolved findings are omitted unless requested. At most 50 grouped findings
    are rendered by default; max_findings must be from 1 to 500. Remediation is
    included by default and can be omitted with include_remediation=False.
    """
    if not isinstance(outcome, ReviewOutcome):
        raise TypeError("outcome must be a ReviewOutcome.")
    if type(include_resolved) is not bool:
        raise TypeError("include_resolved must be a bool.")
    if type(include_remediation) is not bool:
        raise TypeError("include_remediation must be a bool.")
    if type(max_findings) is not int or not 1 <= max_findings <= 500:
        raise ValueError("max_findings must be an integer from 1 to 500.")
    if not isinstance(outcome.status, str):
        raise TypeError("outcome.status must be a string.")
    if outcome.review is not None and not isinstance(outcome.review, CustomerReviewDetail):
        raise TypeError("outcome.review must be a CustomerReviewDetail or None.")

    review = outcome.review
    head_value = getattr(review, "head_commit_sha", None) if review is not None else None
    head_sha = head_value if isinstance(head_value, str) and head_value else None
    blocks = ["## Proofline review"]
    metadata = [f"**Status:** {_code_span(outcome.status)}"]
    if review is not None:
        repository_name = getattr(review, "repository_name", None)
        if isinstance(repository_name, str) and repository_name:
            metadata.append(f"**Repo:** {_escape_text(repository_name)}")
        pull_request_number = getattr(review, "pull_request_number", None)
        if type(pull_request_number) is int and pull_request_number > 0:
            metadata.append(f"**PR:** #{pull_request_number}")
        if head_sha is not None:
            metadata.append(f"**Head:** {_code_span(head_sha[:12])}")
    if (review_url := _safe_url(outcome.review_url)) is not None:
        metadata.append(f"[View in Proofline]({review_url})")
    blocks.append(" · ".join(metadata))

    if isinstance(outcome.reason, str) and outcome.reason:
        blocks.append("> " + _block_start(outcome.reason))

    code_gap_lines = _code_assessment_gap_lines(review, outcome.gaps) if review is not None else []
    coverage_gap_lines = [*_coverage_gap_lines(outcome.gaps, review), *code_gap_lines]
    complete = (
        review is not None
        and outcome.status == "COMPLETED"
        and review.status == "COMPLETED"
        and not coverage_gap_lines
    )
    if not complete:
        blocks.append(
            "This review is not complete, so the findings shown may not be all of them. "
            "A missing finding is not evidence that the change carries no risk."
        )

    if coverage_gap_lines:
        blocks.append("### Coverage gaps\n\n" + "\n".join(coverage_gap_lines))

    groups, withheld, resolved = (
        _group_findings(review, include_resolved=include_resolved) if review else ([], 0, 0)
    )
    groups_with_index = list(enumerate(groups))
    groups_with_index.sort(key=lambda item: _sort_key(item, head_sha))
    ordered = [group for _, group in groups_with_index]

    if not ordered:
        if withheld:
            blocks.append(
                f"{withheld} finding{'s' if withheld != 1 else ''} withheld because "
                f"{'they reference' if withheld != 1 else 'it references'} an environment value."
            )
        elif complete:
            suffix = (
                f" {resolved} resolved finding{'s' if resolved != 1 else ''} omitted."
                if resolved
                else ""
            )
            blocks.append("No open findings were recorded." + suffix)
        else:
            blocks.append("No findings are available yet.")
    else:
        counts = Counter(_severity(group) for group in ordered)
        summary = " · ".join(
            f"{count} {_escape_text(severity)}"
            for severity, count in sorted(
                counts.items(), key=lambda item: _SEVERITY_ORDER.get(item[0].upper(), 99)
            )
        )
        blocks.append(f"### Findings ({len(ordered)})\n\n{summary}")
        for group in ordered[:max_findings]:
            blocks.append(_render_group(group, head_sha, include_remediation=include_remediation))
        hidden = max(0, len(ordered) - max_findings)
        if hidden:
            blocks.append(f"{hidden} more finding{'s' if hidden != 1 else ''} not shown.")
        if resolved:
            blocks.append(f"{resolved} resolved finding{'s' if resolved != 1 else ''} omitted.")
        if withheld:
            blocks.append(
                f"{withheld} finding{'s' if withheld != 1 else ''} withheld because "
                f"{'they reference' if withheld != 1 else 'it references'} an environment value."
            )

    return "\n\n".join(blocks) + "\n"
