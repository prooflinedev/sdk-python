
from dataclasses import dataclass

from ._generated.models import CustomerFinding, CustomerReviewDetail
from ._generated.types import Unset


@dataclass(frozen=True)
class ReviewComparison:
    """Finding changes between two completed reviews."""

    new_findings: tuple[CustomerFinding, ...]
    resolved_findings: tuple[CustomerFinding, ...]
    remaining_findings: tuple[CustomerFinding, ...]
    unmatched_before: tuple[CustomerFinding, ...]
    unmatched_after: tuple[CustomerFinding, ...]


def compare_findings(
    before: tuple[CustomerFinding, ...],
    after: tuple[CustomerFinding, ...],
) -> ReviewComparison:
    """Compare findings using their retained semantic fingerprints."""

    before_fingerprints = {
        finding.finding_fingerprint
        for finding in before
        if isinstance(finding.finding_fingerprint, str)
        and finding.finding_fingerprint
    }

    after_fingerprints = {
        finding.finding_fingerprint
        for finding in after
        if isinstance(finding.finding_fingerprint, str)
        and finding.finding_fingerprint
    }

    unmatched_before = tuple(
        finding
        for finding in before
        if not isinstance(finding.finding_fingerprint, str)
        or not finding.finding_fingerprint
    )

    unmatched_after = tuple(
        finding
        for finding in after
        if not isinstance(finding.finding_fingerprint, str)
        or not finding.finding_fingerprint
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

    return ReviewComparison(
        new_findings=new_findings,
        resolved_findings=resolved_findings,
        remaining_findings=remaining_findings,
        unmatched_before=unmatched_before,
        unmatched_after=unmatched_after,
    )


def compare_review_details(
    before: CustomerReviewDetail,
    after: CustomerReviewDetail,
) -> ReviewComparison:
    """Compare findings from two fully completed reviews."""

    for review in (before, after):
        if review.status != "COMPLETED":
            raise ValueError(
                "Both reviews must have COMPLETED status to compare findings."
            )

        if any(
            assessment.status != "COMPLETED"
            for assessment in review.assessments
        ):
            raise ValueError(
                "All environment assessments must be COMPLETED."
            )

        code_assessment = review.code_assessment
        if (
            code_assessment is not None
            and not isinstance(code_assessment, Unset)
            and code_assessment.status != "COMPLETED"
        ):
            raise ValueError(
                "The code assessment must be COMPLETED."
            )

    before_environments = sorted(
        assessment.environment_display_name
        for assessment in before.assessments
    )
    after_environments = sorted(
        assessment.environment_display_name
        for assessment in after.assessments
    )

    if before_environments != after_environments:
        raise ValueError(
            "Reviews must cover the same environments."
        )

    before_has_code = (
        before.code_assessment is not None
        and not isinstance(before.code_assessment, Unset)
    )
    after_has_code = (
        after.code_assessment is not None
        and not isinstance(after.code_assessment, Unset)
    )

    if before_has_code != after_has_code:
        raise ValueError(
            "Both reviews must have the same code assessment coverage."
        )

    before_findings = tuple(
        finding
        for assessment in before.assessments
        for finding in assessment.findings
    )
    after_findings = tuple(
        finding
        for assessment in after.assessments
        for finding in assessment.findings
    )

    if before_has_code:
        before_findings += tuple(before.code_assessment.findings)
        after_findings += tuple(after.code_assessment.findings)

    return compare_findings(before_findings, after_findings)
