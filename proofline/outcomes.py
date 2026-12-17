"""Review completion follows recorded assessment and evidence states."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal
from uuid import UUID

from ._generated.models.check_file import CheckFile
from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.models.domain_view import DomainView
from ._generated.types import Unset
from ._transport import ProoflineError

OutcomeStatus = Literal["COMPLETED", "INCOMPLETE", "FAILED", "STOPPED", "TIMED_OUT"]
COMPLETE_CHECKS = frozenset(("READY", "BLOCKED", "NOT_APPLICABLE"))
COMPLETE_LIFECYCLES = frozenset(("GATING", "SHADOW", "QUARANTINED", "RETIRED"))
_SEVERITY_RANK = {"SERIOUS": 0, "WARNING": 1}
_KNOWN_ASSESSMENTS = frozenset(
    ("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "FAILED", "STOPPED", "SUPERSEDED", "EXCLUDED")
)
_WITHHELD_MARKER = "[withheld: environment value]"
_HEAD_REASONS = {
    "HEAD_COMMIT_MISMATCH": "The review is pinned to another head commit.",
    "HEAD_COMMIT_UNAVAILABLE": "The review names no head commit.",
}


@dataclass(frozen=True)
class DomainCoverage:
    """One risk domain an assessment evaluated, with its recorded status and reason."""

    domain: str
    status: str
    reason: str = field(repr=False)


@dataclass(frozen=True)
class CheckGap:
    name: str = field(repr=False)
    outcome: str
    lifecycle: str
    unresolved_reason: str | None = field(default=None, repr=False)
    detail: str | None = field(default=None, repr=False)
    files: tuple[CheckFile, ...] = field(default=(), repr=False)
    evaluated_at: str | None = field(default=None, repr=False)


@dataclass(frozen=True)
class AssessmentGap:
    assessment_id: UUID | None
    status: str
    reason_codes: tuple[str, ...] = field(default=(), repr=False)
    incompleteness_kind: str | None = None
    release_evidence_gap: str | None = field(default=None, repr=False)
    checks: tuple[CheckGap, ...] = field(default=(), repr=False)
    environment: str | None = field(default=None, repr=False)
    domains: tuple[DomainCoverage, ...] = field(default=(), repr=False)


@dataclass(frozen=True)
class RecordedFinding:
    """One recorded finding paired with the assessment or code review that produced it."""

    finding: CustomerFinding
    assessment_id: UUID | None = None
    environment_display_name: str | None = None
    from_code_assessment: bool = False


@dataclass(frozen=True)
class ReviewOutcome:
    status: OutcomeStatus
    review_url: str
    review: CustomerReviewDetail | None = field(default=None, repr=False)
    gaps: tuple[AssessmentGap, ...] = field(default=(), repr=False)
    reason: str | None = None

    @property
    def gap_codes(self) -> tuple[str, ...]:
        """Deduplicated gap and unresolved-check reason codes in recorded order."""
        codes: list[str] = []
        for gap in self.gaps:
            codes.extend(gap.reason_codes)
            for check in gap.checks:
                if check.unresolved_reason:
                    codes.append(check.unresolved_reason)
        return tuple(dict.fromkeys(codes))

    @property
    def environments(self) -> tuple[str, ...]:
        """Distinct environments whose gaps kept the outcome from completing, in recorded order."""
        names: list[str] = []
        for gap in self.gaps:
            if gap.environment and gap.environment not in names:
                names.append(gap.environment)
        return tuple(names)

    def recorded_findings(
        self,
        *,
        severity: str | None = None,
        unresolved_only: bool = False,
    ) -> tuple[RecordedFinding, ...]:
        """Collect recorded findings with provenance, ordered by severity then lifecycle state."""
        if self.review is None:
            return ()
        collected: list[RecordedFinding] = []
        if self.review.assessments:
            for item in self.review.assessments:
                env_name = _environment(item.environment_display_name)
                for found in item.findings:
                    if found.risk_domain == _WITHHELD_MARKER:
                        continue
                    collected.append(RecordedFinding(found, item.id, env_name, False))
        else:
            code = _code_assessment(self.review)
            if code is not None:
                for found in code.findings:
                    collected.append(RecordedFinding(found, code.id, None, True))
        if severity is not None:
            collected = [item for item in collected if item.finding.severity == severity]
        if unresolved_only:
            collected = [item for item in collected if item.finding.lifecycle_state != "RESOLVED"]
        collected.sort(
            key=lambda item: (
                _SEVERITY_RANK.get(item.finding.severity, len(_SEVERITY_RANK)),
                1 if item.finding.lifecycle_state == "RESOLVED" else 0,
            )
        )
        return tuple(collected)


def text(value: object) -> str | None:
    return value if isinstance(value, str) and value else None


def _environment(value: object) -> str | None:
    # A withheld environment value carries no name a caller may act on.
    name = text(value)
    return None if name == _WITHHELD_MARKER else name


def _invalid() -> ProoflineError:
    return ProoflineError(
        0,
        "urn:proofline:sdk:invalid-response",
        "The review has invalid identity or check metadata.",
    )


def _optional_text(value: object) -> bool:
    return value is None or isinstance(value, (str, Unset))


def _optional_texts(value: object) -> bool:
    return (
        value is None
        or isinstance(value, Unset)
        or (isinstance(value, list) and all(isinstance(item, str) for item in value))
    )


def _code_assessment(review: CustomerReviewDetail) -> CustomerCodeAssessment | None:
    # A CODE result cannot replace a missing ENV result or its check receipts.
    if review.assessment_count != 0 or review.assessments:
        return None
    code = review.code_assessment
    if (
        not isinstance(code, CustomerCodeAssessment)
        or not isinstance(code.id, UUID)
        or not text(code.base_commit_sha)
        or not text(code.head_commit_sha)
        or not isinstance(code.findings, list)
        or code.status not in ("PENDING", "RUNNING", "COMPLETED", "INCOMPLETE", "EXCLUDED")
        or not _optional_text(code.incompleteness_kind)
        or not _optional_texts(code.reason_codes)
    ):
        return None
    for recorded, actual in (
        (review.head_commit_sha, code.head_commit_sha),
        (review.base_commit_sha, code.base_commit_sha),
    ):
        if isinstance(recorded, str) and recorded.lower() != actual.lower():
            return None
    if any(finding.risk_domain == _WITHHELD_MARKER for finding in code.findings):
        return None
    return code


def _validate(review: CustomerReviewDetail, review_id: UUID | None) -> None:
    if (
        not isinstance(review.id, UUID)
        or (review_id is not None and review.id != review_id)
        or not isinstance(review.status, str)
        or type(review.assessment_count) is not int
        or review.assessment_count < 0
        or not isinstance(review.assessments, list)
    ):
        raise _invalid()
    seen: set[UUID] = set()
    for assessment in review.assessments:
        if (
            not isinstance(assessment.id, UUID)
            or not isinstance(assessment.status, str)
            or not isinstance(assessment.environment_display_name, str)
            or not isinstance(assessment.domains, list)
            or not isinstance(assessment.checks.status, str)
            or type(assessment.checks.receipt_recorded) is not bool
            or not isinstance(assessment.checks.families, list)
            or not _optional_text(assessment.incompleteness_kind)
            or not _optional_text(assessment.release_evidence_gap)
        ):
            raise _invalid()
        if assessment.id in seen:
            raise _invalid()
        seen.add(assessment.id)
        if not _optional_texts(assessment.reason_codes):
            raise _invalid()
        for domain in assessment.domains:
            if (
                not isinstance(domain, DomainView)
                or not isinstance(domain.domain, str)
                or not isinstance(domain.status, str)
                or not isinstance(domain.reason, str)
            ):
                raise _invalid()
        for check in assessment.checks.families:
            if (
                not isinstance(check.name, str)
                or not isinstance(check.outcome, str)
                or not isinstance(check.lifecycle, str)
                or not _optional_text(check.detail)
                or not _optional_text(check.unresolved_reason)
                or not _optional_text(check.evaluated_at)
                or not isinstance(check.files, list)
            ):
                raise _invalid()
            for evidence in check.files:
                if (
                    not isinstance(evidence, CheckFile)
                    or evidence.revision not in ("BASE_CODE_REVISION", "PROPOSED_CODE_REVISION")
                    or not isinstance(evidence.path.untrusted_text, str)
                ):
                    raise _invalid()


def _head_gap(review: CustomerReviewDetail, head_commit_sha: str | None) -> str | None:
    # A result is evidence only for the head the review is pinned to.
    if head_commit_sha is None:
        return None
    head = text(review.head_commit_sha)
    if head is None:
        return "HEAD_COMMIT_UNAVAILABLE"
    return None if head.lower() == head_commit_sha.lower() else "HEAD_COMMIT_MISMATCH"


def outcome(
    review: CustomerReviewDetail | None,
    review_url: str,
    forced: OutcomeStatus | None = None,
    *,
    review_id: UUID | None = None,
    head_commit_sha: str | None = None,
) -> ReviewOutcome | None:
    gaps: list[AssessmentGap] = []
    if review is None:
        return ReviewOutcome(
            forced or "INCOMPLETE", review_url, reason="No review result is available."
        )
    _validate(review, review_id)
    code_only = review.assessment_count == 0 and not review.assessments
    code = _code_assessment(review)
    if code_only:
        if code is None:
            gaps.append(AssessmentGap(None, "UNKNOWN", ("CODE_ASSESSMENT_UNAVAILABLE",)))
        elif code.status != "COMPLETED" or text(code.incompleteness_kind) or code.reason_codes:
            kind = text(code.incompleteness_kind)
            reasons = tuple(code.reason_codes) if isinstance(code.reason_codes, list) else ()
            if kind:
                reasons = (*reasons, kind)
            gaps.append(
                AssessmentGap(
                    code.id,
                    code.status,
                    reasons or ("CODE_ASSESSMENT_STATE_UNAVAILABLE",),
                    kind,
                )
            )
    for assessment in review.assessments:
        reasons = (
            tuple(assessment.reason_codes) if isinstance(assessment.reason_codes, list) else ()
        )
        kind = text(assessment.incompleteness_kind)
        evidence = text(assessment.release_evidence_gap)
        if kind:
            reasons = (*reasons, kind)
        if evidence:
            reasons = (*reasons, evidence)
        checks = tuple(
            CheckGap(
                check.name,
                check.outcome,
                check.lifecycle,
                text(check.unresolved_reason),
                text(check.detail),
                tuple(check.files),
                text(check.evaluated_at),
            )
            for check in assessment.checks.families
            if check.outcome not in COMPLETE_CHECKS or check.lifecycle not in COMPLETE_LIFECYCLES
        )
        if not assessment.checks.receipt_recorded:
            reasons = (*reasons, "CHECK_RECEIPT_ABSENT")
        elif assessment.checks.status not in COMPLETE_CHECKS or checks:
            reasons = (*reasons, "CHECKS_UNRESOLVED")
        if assessment.status != "COMPLETED" or reasons or kind or evidence or checks:
            if not reasons and not kind and not evidence and not checks:
                reasons = (
                    "ASSESSMENT_RESULT_UNAVAILABLE"
                    if assessment.status in _KNOWN_ASSESSMENTS
                    else "UNKNOWN_ASSESSMENT_STATUS",
                )
            gaps.append(
                AssessmentGap(
                    assessment.id,
                    assessment.status,
                    reasons,
                    kind,
                    evidence,
                    checks,
                    _environment(assessment.environment_display_name),
                    tuple(
                        DomainCoverage(domain.domain, domain.status, domain.reason)
                        for domain in assessment.domains
                        if domain.domain != _WITHHELD_MARKER
                    ),
                )
            )
    if review.assessment_count != len(review.assessments):
        gaps.append(AssessmentGap(None, "UNKNOWN", ("ASSESSMENT_HISTORY_UNAVAILABLE",)))
    head_gap = _head_gap(review, head_commit_sha)
    if forced is not None:
        status = forced
    elif head_gap == "HEAD_COMMIT_MISMATCH":
        # A pinned head does not change, so nothing this review records later
        # can speak for the commit the caller named.
        status = "INCOMPLETE"
    elif review.status in ("PENDING", "RUNNING"):
        return None
    elif review.status == "FAILED":
        status = "FAILED"
    elif review.status in ("STOPPED", "SUPERSEDED"):
        status = "STOPPED"
    elif review.status == "COMPLETED":
        status = "INCOMPLETE" if gaps or head_gap else "COMPLETED"
    else:
        status = "INCOMPLETE"
        if review.status == "INCOMPLETE" and isinstance(review.incomplete_causes, list):
            seen_codes = {reason for gap in gaps for reason in gap.reason_codes}
            seen_codes.update(
                check.unresolved_reason
                for gap in gaps
                for check in gap.checks
                if check.unresolved_reason is not None
            )
            review_reasons: list[str] = []
            for value in review.incomplete_causes:
                if (cause := text(value)) is not None and cause not in seen_codes:
                    seen_codes.add(cause)
                    review_reasons.append(str(cause))
            if review_reasons:
                gaps.append(AssessmentGap(None, review.status, tuple(review_reasons)))
        if not gaps:
            gaps.append(AssessmentGap(None, review.status, ("REVIEW_STATE_UNAVAILABLE",)))
    if head_gap is None:
        return ReviewOutcome(status, review_url, review, tuple(gaps))
    gaps.append(AssessmentGap(None, "UNKNOWN", (head_gap,)))
    return ReviewOutcome(status, review_url, review, tuple(gaps), _HEAD_REASONS[head_gap])
