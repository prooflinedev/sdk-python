"""Extract, filter, deduplicate, and group findings from review outcomes."""

from __future__ import annotations

from collections.abc import Collection, Iterator
from dataclasses import dataclass
from typing import Literal
from uuid import UUID

from ._generated.models.customer_code_assessment import CustomerCodeAssessment
from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_finding_validation import CustomerFindingValidation
from ._generated.models.customer_review_detail import CustomerReviewDetail
from .outcomes import ReviewOutcome

FindingSource = Literal["assessment", "code_assessment"]
_WITHHELD_MARKER = "[withheld: environment value]"
_CLOSED_VALIDATIONS = frozenset(("DISMISSED", "FIXED", "ACCEPTED_RISK", "ALREADY_COVERED"))


def _cited_paths(finding: CustomerFinding) -> tuple[str, ...]:
    paths: list[str] = []
    seen: set[str] = set()
    for ref in finding.evidence_refs:
        path = ref.repository_path
        if isinstance(path, str) and path and path not in seen:
            seen.add(path)
            paths.append(path)
    return tuple(paths)


@dataclass(frozen=True)
class ExtractedFinding:
    """A finding paired with its assessment provenance and cited file paths."""

    finding: CustomerFinding
    source: FindingSource
    assessment_id: UUID
    environment_display_name: str | None = None
    repository_paths: tuple[str, ...] = ()

    @property
    def is_serious(self) -> bool:
        return self.finding.severity == "SERIOUS"

    @property
    def is_resolved(self) -> bool:
        return self.finding.lifecycle_state == "RESOLVED"

    @property
    def validation_decision(self) -> str | None:
        validation = self.finding.latest_validation
        if isinstance(validation, CustomerFindingValidation):
            return validation.validation
        return None

    @property
    def is_actionable(self) -> bool:
        if self.is_resolved:
            return False
        decision = self.validation_decision
        return decision is None or decision not in _CLOSED_VALIDATIONS


@dataclass(frozen=True)
class ReviewFindings:
    """Filtered, deduplicated findings collected from a review outcome or detail."""

    items: tuple[ExtractedFinding, ...]
    withheld_count: int = 0

    def __len__(self) -> int:
        return len(self.items)

    def __iter__(self) -> Iterator[ExtractedFinding]:
        return iter(self.items)

    def __bool__(self) -> bool:
        return bool(self.items)

    @property
    def serious_count(self) -> int:
        return sum(1 for item in self.items if item.is_serious)

    @property
    def warning_count(self) -> int:
        return sum(1 for item in self.items if item.finding.severity == "WARNING")

    @property
    def actionable_count(self) -> int:
        return sum(1 for item in self.items if item.is_actionable)

    def by_risk_domain(self) -> dict[str, tuple[ExtractedFinding, ...]]:
        grouped: dict[str, list[ExtractedFinding]] = {}
        for item in self.items:
            grouped.setdefault(item.finding.risk_domain, []).append(item)
        return {domain: tuple(entries) for domain, entries in grouped.items()}

    def by_file(
        self, *, include_unattributed: bool = False
    ) -> dict[str, tuple[ExtractedFinding, ...]]:
        grouped: dict[str, list[ExtractedFinding]] = {}
        for item in self.items:
            if not item.repository_paths:
                if include_unattributed:
                    grouped.setdefault("<unattributed>", []).append(item)
                continue
            for path in item.repository_paths:
                grouped.setdefault(path, []).append(item)
        return {path: tuple(entries) for path, entries in grouped.items()}


def _collect_raw_findings(review: CustomerReviewDetail) -> list[ExtractedFinding]:
    collected: list[ExtractedFinding] = []
    for assessment in review.assessments:
        env_name = assessment.environment_display_name or None
        for finding in assessment.findings:
            collected.append(
                ExtractedFinding(
                    finding=finding,
                    source="assessment",
                    assessment_id=assessment.id,
                    environment_display_name=env_name,
                    repository_paths=_cited_paths(finding),
                )
            )
    # Match outcomes.py: a CODE assessment never stands in for missing ENV assessments.
    if review.assessment_count == 0 and not review.assessments:
        code = review.code_assessment
        if isinstance(code, CustomerCodeAssessment):
            for finding in code.findings:
                collected.append(
                    ExtractedFinding(
                        finding=finding,
                        source="code_assessment",
                        assessment_id=code.id,
                        environment_display_name=None,
                        repository_paths=_cited_paths(finding),
                    )
                )
    return collected


def extract_findings(
    target: ReviewOutcome | CustomerReviewDetail | None,
    *,
    severity: str | None = None,
    risk_domain: str | None = None,
    lifecycle_states: Collection[str] | None = None,
    actionable_only: bool = False,
    include_withheld: bool = False,
    deduplicate: bool = True,
) -> ReviewFindings:
    """Collect, deduplicate, and filter findings from a review outcome or detail.

    Findings are sorted with ``SERIOUS`` items first while preserving relative order.
    Placeholder findings marked ``[withheld: environment value]`` are counted in
    ``withheld_count`` and excluded unless ``include_withheld=True``.
    """
    review = target.review if isinstance(target, ReviewOutcome) else target
    if review is None:
        return ReviewFindings(items=(), withheld_count=0)

    raw_items = _collect_raw_findings(review)
    withheld_count = 0
    seen_ids: set[UUID] = set()
    allowed_states = frozenset(lifecycle_states) if lifecycle_states is not None else None
    filtered: list[ExtractedFinding] = []

    for item in raw_items:
        finding = item.finding
        if finding.risk_domain == _WITHHELD_MARKER:
            withheld_count += 1
            if not include_withheld:
                continue
        if deduplicate:
            if finding.id in seen_ids:
                continue
            seen_ids.add(finding.id)
        if severity is not None and finding.severity != severity:
            continue
        if risk_domain is not None and finding.risk_domain != risk_domain:
            continue
        if allowed_states is not None and finding.lifecycle_state not in allowed_states:
            continue
        if actionable_only and not item.is_actionable:
            continue
        filtered.append(item)

    filtered.sort(key=lambda item: 0 if item.is_serious else 1)
    return ReviewFindings(items=tuple(filtered), withheld_count=withheld_count)
