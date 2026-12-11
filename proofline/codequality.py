"""GitLab Code Quality reports for a completed code review."""

from __future__ import annotations

import re
from typing import Any

from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_evidence_ref import CustomerEvidenceRef
from ._generated.models.customer_finding import CustomerFinding
from ._generated.types import UNSET, Unset
from ._transport import ProoflineError
from .outcomes import ReviewOutcome

_SEVERITY = {"SERIOUS": "critical", "WARNING": "minor"}
_HEX_HEAD = re.compile(r"(?:[0-9a-fA-F]{40}|[0-9a-fA-F]{64})")
_BIDI = frozenset("\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069")


def review_codequality(outcome: ReviewOutcome) -> list[dict[str, Any]]:
    """Return GitLab Code Quality JSON for a completed code review.

    ``SERIOUS`` becomes ``critical`` and ``WARNING`` becomes ``minor``. A
    ``RESOLVED`` finding is left out. A location is included only for a
    ``repository_file`` reference that was a verified read of the review's
    head commit. Any other outcome status raises ``ProoflineError``, so an
    unfinished review is not uploaded as a clean report.
    """

    if not isinstance(outcome, ReviewOutcome):
        raise TypeError("outcome must be a ReviewOutcome")
    if outcome.status != "COMPLETED" or outcome.review is None:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-response",
            "A review that is not COMPLETED cannot be exported as Code Quality.",
        )
    code = outcome.review.code_assessment
    if not isinstance(code, CustomerCodeAssessment):
        return []
    head = _head(outcome.review, code)
    rows: list[dict[str, Any]] = []
    for finding in code.findings:
        row = _row(finding, head)
        if row is not None:
            rows.append(row)
    return rows


def _head(review: object, code: CustomerCodeAssessment) -> str:
    head = code.head_commit_sha
    if not isinstance(head, str) or not _HEX_HEAD.fullmatch(head):
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-response",
            "The code assessment names no head commit.",
        )
    recorded = getattr(review, "head_commit_sha", None)
    if isinstance(recorded, str) and recorded and recorded.lower() != head.lower():
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-response",
            "The code assessment is pinned to another head commit.",
        )
    return head.lower()


def _text(value: object) -> str | None:
    if isinstance(value, Unset) or value is UNSET or not isinstance(value, str):
        return None
    text = value.strip()
    return text or None


def _valid_path(path: str) -> bool:
    if path.startswith(("/", "\\")):
        return False
    return not any(part in ("", ".", "..") for part in path.split("/")) and not any(
        ch in _BIDI or ch in "\\:" or ord(ch) < 0x20 or ord(ch) == 0x7F for ch in path
    )


def _line(value: object) -> int | None:
    if isinstance(value, bool) or isinstance(value, Unset) or type(value) is not int:
        return None
    if value < 1:
        return None
    return value


def _location(finding: CustomerFinding, head: str) -> tuple[str, int, int] | None:
    for ref in finding.evidence_refs:
        if not isinstance(ref, CustomerEvidenceRef) or ref.kind != "repository_file":
            continue
        if ref.provenance_status != "VERIFIED_REPOSITORY_READ":
            continue
        if isinstance(ref.companion_repository, str) and ref.companion_repository:
            continue
        commit = ref.commit_sha
        if not isinstance(commit, str) or not _HEX_HEAD.fullmatch(commit):
            continue
        if commit.lower() != head:
            continue
        path = _text(ref.repository_path)
        start = _line(ref.start_line)
        if path is None or not _valid_path(path) or start is None:
            continue
        end = ref.end_line
        if isinstance(end, Unset) or end is None:
            end = start
        elif _line(end) is None or end < start:
            continue
        return path, start, end
    return None


def _row(finding: CustomerFinding, head: str) -> dict[str, Any] | None:
    if not isinstance(finding, CustomerFinding):
        return None
    if finding.severity not in _SEVERITY:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-response",
            f"Finding {finding.id} has an unsupported severity; Code Quality export refused.",
        )
    if finding.lifecycle_state == "RESOLVED":
        return None
    claim = _text(finding.claim)
    check_name = _text(finding.risk_domain)
    located = _location(finding, head)
    if claim is None or check_name is None or located is None:
        return None
    path, start, end = located
    fingerprint = _text(finding.finding_fingerprint) or str(finding.id)
    return {
        "description": claim,
        "check_name": check_name,
        "fingerprint": fingerprint,
        "severity": _SEVERITY[finding.severity],
        "location": {"path": path, "lines": {"begin": start, "end": end}},
    }
