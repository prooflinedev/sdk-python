"""Score a review against golden expectations for a CI quality gate.

A case names the findings a review must raise, the findings it must not, and
whether every finding has to cite evidence. Scoring is plain rules, no model.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from fnmatch import fnmatchcase
from typing import TYPE_CHECKING
from uuid import UUID

from ._generated.models.customer_code_assessment import CustomerCodeAssessment

if TYPE_CHECKING:
    from ._generated.models.customer_finding import CustomerFinding
    from ._generated.models.customer_review_detail import CustomerReviewDetail
    from .client import AsyncProoflineClient, ProoflineClient


@dataclass(frozen=True)
class FindingPattern:
    """A finding matcher: rule key, evidence path glob, risk domain or severity.

    Every field that is set must match a finding, and at least one must be set.
    """

    rule: str | None = None
    path: str | None = None
    category: str | None = None
    severity: str | None = None

    def __post_init__(self) -> None:
        if all(value is None for value in (self.rule, self.path, self.category, self.severity)):
            raise ValueError("Set at least one of rule, path, category, severity.")

    def matches(self, finding: CustomerFinding) -> bool:
        if self.rule is not None and not any(ref.key == self.rule for ref in finding.rule_refs):
            return False
        if self.category is not None and finding.risk_domain != self.category:
            return False
        if self.severity is not None and finding.severity != self.severity:
            return False
        if self.path is not None and not any(
            isinstance(ref.repository_path, str) and fnmatchcase(ref.repository_path, self.path)
            for ref in finding.evidence_refs
        ):
            return False
        return True


@dataclass(frozen=True)
class EvalCase:
    """One expectation over a single review, named by id or supplied directly."""

    name: str
    review_id: UUID | None = None
    review: CustomerReviewDetail | None = None
    required: tuple[FindingPattern, ...] = ()
    forbidden: tuple[FindingPattern, ...] = ()
    require_evidence: bool = True

    def __post_init__(self) -> None:
        if (self.review_id is None) == (self.review is None):
            raise ValueError("A case names exactly one of review_id or review.")
        object.__setattr__(self, "required", tuple(self.required))
        object.__setattr__(self, "forbidden", tuple(self.forbidden))


@dataclass(frozen=True)
class CaseResult:
    name: str
    satisfied: bool
    missing: tuple[FindingPattern, ...] = ()
    forbidden_hits: tuple[FindingPattern, ...] = ()
    unsupported: tuple[UUID, ...] = ()


@dataclass(frozen=True)
class EvalReport:
    results: tuple[CaseResult, ...]

    @property
    def satisfied(self) -> bool:
        return all(result.satisfied for result in self.results)


def _findings(review: CustomerReviewDetail) -> list[CustomerFinding]:
    code = review.code_assessment
    groups = [code.findings] if isinstance(code, CustomerCodeAssessment) else []
    groups += [assessment.findings for assessment in review.assessments]
    seen: set[UUID] = set()
    collected: list[CustomerFinding] = []
    for group in groups:
        for finding in group:
            if finding.id not in seen:
                seen.add(finding.id)
                collected.append(finding)
    return collected


def _score(case: EvalCase, review: CustomerReviewDetail) -> CaseResult:
    findings = _findings(review)
    missing = tuple(p for p in case.required if not any(p.matches(f) for f in findings))
    forbidden_hits = tuple(p for p in case.forbidden if any(p.matches(f) for f in findings))
    unsupported: tuple[UUID, ...] = ()
    if case.require_evidence:
        unsupported = tuple(f.id for f in findings if not f.evidence_refs)
    satisfied = not (missing or forbidden_hits or unsupported)
    return CaseResult(case.name, satisfied, missing, forbidden_hits, unsupported)


def _target(case: EvalCase, organization_id: UUID | None) -> tuple[UUID, UUID]:
    if organization_id is None:
        raise ValueError("Pass organization_id to evaluate a case that names a review_id.")
    assert case.review_id is not None
    return organization_id, case.review_id


def evaluate(
    client: ProoflineClient, cases: Sequence[EvalCase], *, organization_id: UUID | None = None
) -> EvalReport:
    """Score each case, reading a case that names a review_id through client."""
    results: list[CaseResult] = []
    for case in cases:
        review = case.review
        if review is None:
            review = client.get_review(*_target(case, organization_id))
        results.append(_score(case, review))
    return EvalReport(tuple(results))


async def evaluate_async(
    client: AsyncProoflineClient, cases: Sequence[EvalCase], *, organization_id: UUID | None = None
) -> EvalReport:
    """Score each case, reading a case that names a review_id through client."""
    results: list[CaseResult] = []
    for case in cases:
        review = case.review
        if review is None:
            review = await client.get_review(*_target(case, organization_id))
        results.append(_score(case, review))
    return EvalReport(tuple(results))
