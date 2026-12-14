"""Finding lifecycle, regression detection and risk trends between reviews."""

from dataclasses import dataclass, field

from ._generated.models import CustomerFinding, CustomerReviewDetail
from ._generated.types import Unset

# Transparent default severity weights. The API documents finding severity as
# `SERIOUS` or `WARNING`; the wire field is an unconstrained string, so the
# conventional CRITICAL/HIGH/MEDIUM/LOW ladder is accepted as well. SERIOUS maps
# to the CRITICAL weight and WARNING to the LOW weight.
SEVERITY_WEIGHTS: dict[str, int] = {
    "CRITICAL": 10,
    "SERIOUS": 10,
    "HIGH": 7,
    "MEDIUM": 4,
    "LOW": 1,
    "WARNING": 1,
}

# A finding whose weight reaches this bound counts as high severity for
# regression reporting (CRITICAL, SERIOUS and HIGH).
HIGH_SEVERITY_WEIGHT = 7


def _severity_label(finding: CustomerFinding) -> str | None:
    severity = finding.severity
    if isinstance(severity, str) and severity:
        return severity
    return None


def severity_weight(finding: CustomerFinding) -> int:
    """Weight one finding's severity, or 0 when the severity is unusable."""

    label = _severity_label(finding)
    if label is None:
        return 0
    return SEVERITY_WEIGHTS.get(label.upper(), 0)


@dataclass(frozen=True)
class SeverityChange:
    """A severity change between two occurrences of the same finding."""

    fingerprint: str
    before_severity: str | None
    after_severity: str | None
    before_weight: int
    after_weight: int
    increased: bool


@dataclass(frozen=True)
class ReviewRisk:
    """Severity-weighted finding risk of one review, and its change.

    This is a relative engineering risk indicator over recorded findings, not a
    formal security score. Each finding contributes its severity weight; an
    unusable severity contributes 0 and is counted in the unknown totals
    instead of being silently dropped.
    """

    before_score: int
    after_score: int
    delta: int
    unknown_severity_before: int
    unknown_severity_after: int

    @property
    def risk_reduced(self) -> bool:
        return self.delta < 0


@dataclass(frozen=True)
class ReviewComparison:
    """Finding changes between two completed reviews."""

    new_findings: tuple[CustomerFinding, ...]
    resolved_findings: tuple[CustomerFinding, ...]
    remaining_findings: tuple[CustomerFinding, ...]
    unmatched_before: tuple[CustomerFinding, ...]
    unmatched_after: tuple[CustomerFinding, ...]
    new_high_severity_findings: tuple[CustomerFinding, ...] = ()
    recurring_high_severity_findings: tuple[CustomerFinding, ...] = ()
    severity_increases: tuple[SeverityChange, ...] = ()
    severity_decreases: tuple[SeverityChange, ...] = ()
    risk: ReviewRisk = field(default_factory=lambda: ReviewRisk(0, 0, 0, 0, 0))


def compare_findings(
    before: tuple[CustomerFinding, ...],
    after: tuple[CustomerFinding, ...],
) -> ReviewComparison:
    """Compare findings using their retained semantic fingerprints."""

    before_fingerprints = {
        finding.finding_fingerprint
        for finding in before
        if isinstance(finding.finding_fingerprint, str) and finding.finding_fingerprint
    }

    after_fingerprints = {
        finding.finding_fingerprint
        for finding in after
        if isinstance(finding.finding_fingerprint, str) and finding.finding_fingerprint
    }

    unmatched_before = tuple(
        finding
        for finding in before
        if not isinstance(finding.finding_fingerprint, str) or not finding.finding_fingerprint
    )

    unmatched_after = tuple(
        finding
        for finding in after
        if not isinstance(finding.finding_fingerprint, str) or not finding.finding_fingerprint
    )

    resolved_findings = tuple(
        finding
        for finding in before
        if isinstance(finding.finding_fingerprint, str)
        and finding.finding_fingerprint
        and finding.finding_fingerprint not in after_fingerprints
    )

    remaining_findings = tuple(
        finding
        for finding in after
        if isinstance(finding.finding_fingerprint, str)
        and finding.finding_fingerprint
        and finding.finding_fingerprint in before_fingerprints
    )

    new_findings = tuple(
        finding
        for finding in after
        if isinstance(finding.finding_fingerprint, str)
        and finding.finding_fingerprint
        and finding.finding_fingerprint not in before_fingerprints
    )

    before_by_fingerprint: dict[str, CustomerFinding] = {}
    for finding in before:
        fingerprint = finding.finding_fingerprint
        if isinstance(fingerprint, str) and fingerprint:
            before_by_fingerprint.setdefault(fingerprint, finding)

    severity_increases: list[SeverityChange] = []
    severity_decreases: list[SeverityChange] = []
    for finding in remaining_findings:
        fingerprint = finding.finding_fingerprint
        assert isinstance(fingerprint, str)
        earlier = before_by_fingerprint[fingerprint]
        earlier_weight = severity_weight(earlier)
        later_weight = severity_weight(finding)
        if earlier_weight == later_weight:
            continue
        change = SeverityChange(
            fingerprint=fingerprint,
            before_severity=_severity_label(earlier),
            after_severity=_severity_label(finding),
            before_weight=earlier_weight,
            after_weight=later_weight,
            increased=later_weight > earlier_weight,
        )
        if change.increased:
            severity_increases.append(change)
        else:
            severity_decreases.append(change)

    new_high_severity_findings = tuple(
        finding for finding in new_findings if severity_weight(finding) >= HIGH_SEVERITY_WEIGHT
    )
    recurring_high_severity_findings = tuple(
        finding
        for finding in remaining_findings
        if severity_weight(finding) >= HIGH_SEVERITY_WEIGHT
    )

    before_weights = [severity_weight(finding) for finding in before]
    after_weights = [severity_weight(finding) for finding in after]
    risk = ReviewRisk(
        before_score=sum(before_weights),
        after_score=sum(after_weights),
        delta=sum(after_weights) - sum(before_weights),
        unknown_severity_before=sum(1 for weight in before_weights if weight == 0),
        unknown_severity_after=sum(1 for weight in after_weights if weight == 0),
    )

    return ReviewComparison(
        new_findings=new_findings,
        resolved_findings=resolved_findings,
        remaining_findings=remaining_findings,
        unmatched_before=unmatched_before,
        unmatched_after=unmatched_after,
        new_high_severity_findings=new_high_severity_findings,
        recurring_high_severity_findings=recurring_high_severity_findings,
        severity_increases=tuple(severity_increases),
        severity_decreases=tuple(severity_decreases),
        risk=risk,
    )


def compare_review_details(
    before: CustomerReviewDetail,
    after: CustomerReviewDetail,
) -> ReviewComparison:
    """Compare findings from two fully completed reviews."""

    if (
        before.repository_id is None
        or isinstance(before.repository_id, Unset)
        or after.repository_id is None
        or isinstance(after.repository_id, Unset)
    ):
        raise ValueError("Both reviews must include a repository ID to compare findings.")
    if before.repository_id != after.repository_id:
        raise ValueError("Reviews must belong to the same repository.")

    for review in (before, after):
        if review.status != "COMPLETED":
            raise ValueError("Both reviews must have COMPLETED status to compare findings.")

        if any(assessment.status != "COMPLETED" for assessment in review.assessments):
            raise ValueError("All environment assessments must be COMPLETED.")

        code_assessment = review.code_assessment
        if (
            code_assessment is not None
            and not isinstance(code_assessment, Unset)
            and code_assessment.status != "COMPLETED"
        ):
            raise ValueError("The code assessment must be COMPLETED.")

    before_environments = sorted(
        assessment.environment_display_name for assessment in before.assessments
    )
    after_environments = sorted(
        assessment.environment_display_name for assessment in after.assessments
    )

    if before_environments != after_environments:
        raise ValueError("Reviews must cover the same environments.")

    before_code = None if isinstance(before.code_assessment, Unset) else before.code_assessment
    after_code = None if isinstance(after.code_assessment, Unset) else after.code_assessment

    if (before_code is not None) != (after_code is not None):
        raise ValueError("Both reviews must have the same code assessment coverage.")

    before_findings = tuple(
        finding for assessment in before.assessments for finding in assessment.findings
    )
    after_findings = tuple(
        finding for assessment in after.assessments for finding in assessment.findings
    )

    if before_code is not None:
        before_findings += tuple(before_code.findings)
    if after_code is not None:
        after_findings += tuple(after_code.findings)

    return compare_findings(before_findings, after_findings)
