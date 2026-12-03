"""A pull request's merge-gate verdict, read from the recorded gate decision."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.models.gate_status import GateStatus
from ._generated.models.pull_request_merge_gate import PullRequestMergeGate
from .outcomes import text

GateVerdict = Literal["ALLOWED", "BLOCKED", "BYPASSED", "SUPERSEDED", "UNAVAILABLE", "TIMED_OUT"]
_TERMINAL: dict[GateStatus, GateVerdict] = {
    GateStatus.ALLOWED: "ALLOWED",
    GateStatus.BLOCKED: "BLOCKED",
    GateStatus.BYPASSED: "BYPASSED",
    GateStatus.SUPERSEDED: "SUPERSEDED",
}
_PENDING_REVIEW = ("PENDING", "RUNNING")
_UNDECIDED = "The merge gate was not decided before the deadline."


@dataclass(frozen=True)
class MergeGateDecision:
    status: GateVerdict
    review_url: str
    allowed: bool
    head_sha: str | None = None
    blocking_severity: str | None = field(default=None, repr=False)
    blocking_finding_count: int | None = field(default=None, repr=False)
    policy_version: str | None = field(default=None, repr=False)
    reason_code: str | None = field(default=None, repr=False)
    gate: PullRequestMergeGate | None = field(default=None, repr=False)
    reason: str | None = None


def _from_gate(
    status: GateVerdict,
    review_url: str,
    gate: PullRequestMergeGate,
    head_sha: str | None,
    reason: str | None = None,
) -> MergeGateDecision:
    return MergeGateDecision(
        status,
        review_url,
        status == "ALLOWED",
        head_sha,
        text(gate.blocking_severity),
        gate.finding_count if type(gate.finding_count) is int else None,
        text(gate.policy_version),
        text(gate.reason_code),
        gate,
        reason,
    )


def _head_mismatch(review: CustomerReviewDetail, head_commit_sha: str | None) -> bool:
    if head_commit_sha is None:
        return False
    head = text(review.head_commit_sha)
    return head is None or head.lower() != head_commit_sha.lower()


def merge_gate_decision(
    review: CustomerReviewDetail | None,
    review_url: str,
    forced: GateVerdict | None = None,
    *,
    head_commit_sha: str | None = None,
) -> MergeGateDecision | None:
    if review is None:
        if forced is None:
            return None
        return MergeGateDecision(forced, review_url, False, reason="No review result is available.")
    head_sha = text(review.head_commit_sha)
    if _head_mismatch(review, head_commit_sha):
        reason = "The review is pinned to another head commit."
        return MergeGateDecision("UNAVAILABLE", review_url, False, head_sha, reason=reason)
    gate = review.merge_gate
    if not isinstance(gate, PullRequestMergeGate):
        if review.status in _PENDING_REVIEW:
            if forced is None:
                return None
            return MergeGateDecision(forced, review_url, False, head_sha, reason=_UNDECIDED)
        reason = "This head has no captured merge gate."
        return MergeGateDecision("UNAVAILABLE", review_url, False, head_sha, reason=reason)
    gate_head = text(gate.head_sha)
    if head_commit_sha is not None and (
        gate_head is None or gate_head.lower() != head_commit_sha.lower()
    ):
        reason = "The merge gate decides another head commit."
        return MergeGateDecision(
            "UNAVAILABLE", review_url, False, head_sha, gate=gate, reason=reason
        )
    verdict = _TERMINAL.get(gate.status)
    if verdict is not None:
        return _from_gate(verdict, review_url, gate, head_sha)
    if forced is not None:
        return _from_gate("TIMED_OUT", review_url, gate, head_sha, _UNDECIDED)
    return None
