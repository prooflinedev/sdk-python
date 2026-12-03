"""Finding outcome groups whose rates each use their own documented denominator."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import datetime
from types import MappingProxyType
from typing import Any
from uuid import UUID

from ._generated.models.finding_outcomes_export_row import FindingOutcomesExportRow
from ._generated.models.finding_outcomes_group_by import FindingOutcomesGroupBy
from ._generated.models.finding_outcomes_outcome import FindingOutcomesOutcome
from ._generated.models.finding_outcomes_post_merge_outcome import (
    FindingOutcomesPostMergeOutcome,
)
from ._transport import ProoflineError

HUMAN_OUTCOMES = frozenset(
    (
        FindingOutcomesOutcome.FIXED,
        FindingOutcomesOutcome.CONFIRMED,
        FindingOutcomesOutcome.ACCEPTED_RISK,
        FindingOutcomesOutcome.DISMISSED,
    )
)


@dataclass(frozen=True)
class OutcomeRate:
    count: int
    denominator: int

    @property
    def value(self) -> float | None:
        # A zero denominator has no rate, never 0% or 100%.
        return self.count / self.denominator if self.denominator else None

    def __str__(self) -> str:
        value = self.value
        if value is None:
            return f"{self.count} of {self.denominator}, no rate"
        return f"{self.count} of {self.denominator} ({value:.0%})"


@dataclass(frozen=True)
class FindingOutcomeGroup:
    organization_id: UUID
    from_: datetime
    to: datetime
    group_by: FindingOutcomesGroupBy
    key: str
    name: str
    published: int
    external_validation_denominator: int
    outcomes: Mapping[FindingOutcomesOutcome, int]
    code_changed: int
    post_merge_judged: int
    post_merge: Mapping[FindingOutcomesPostMergeOutcome, int]
    limitations: tuple[str, ...]

    def human_rate(self, outcome: FindingOutcomesOutcome | str) -> OutcomeRate:
        """A person's outcome over the human-validated series, not over published."""
        outcome = FindingOutcomesOutcome(outcome)
        if outcome not in HUMAN_OUTCOMES:
            raise ValueError("A human rate needs FIXED, CONFIRMED, ACCEPTED_RISK or DISMISSED.")
        return OutcomeRate(self.outcomes[outcome], self.external_validation_denominator)

    def code_changed_rate(self) -> OutcomeRate:
        return OutcomeRate(self.code_changed, self.published)

    def post_merge_rate(self, outcome: FindingOutcomesPostMergeOutcome | str) -> OutcomeRate:
        """A post-merge outcome over the judged series, not over published."""
        count = self.post_merge[FindingOutcomesPostMergeOutcome(outcome)]
        return OutcomeRate(count, self.post_merge_judged)


def finding_outcome_group(raw: Any) -> FindingOutcomeGroup:
    try:
        if not isinstance(raw, dict):
            raise ValueError
        row = FindingOutcomesExportRow.from_dict(raw)
        outcomes = {item.outcome: item.count for item in row.outcomes}
        post_merge = {item.outcome: item.count for item in row.post_merge.outcomes}
        counts = (
            row.published,
            row.external_validation_denominator,
            row.code_changed.count,
            row.post_merge.judged,
            *outcomes.values(),
            *post_merge.values(),
        )
        if (
            any(type(count) is not int or count < 0 for count in counts)
            or row.from_.tzinfo is None
            or row.to.tzinfo is None
            or not isinstance(row.key, str)
            or not isinstance(row.name, str)
            or not isinstance(row.limitations, list)
            or not all(isinstance(item, str) for item in row.limitations)
            or len(outcomes) != len(row.outcomes)
            or set(outcomes) != set(FindingOutcomesOutcome)
            or len(post_merge) != len(row.post_merge.outcomes)
            or set(post_merge) != set(FindingOutcomesPostMergeOutcome)
            or row.published != sum(outcomes.values())
            or row.external_validation_denominator != sum(outcomes[o] for o in HUMAN_OUTCOMES)
            or row.post_merge.judged != sum(post_merge.values())
            or row.code_changed.count > row.published
            or row.post_merge.judged > row.published
        ):
            raise ValueError
    except (ValueError, KeyError, TypeError, AttributeError):
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-response",
            "The finding outcome row is invalid.",
        ) from None
    return FindingOutcomeGroup(
        row.organization_id,
        row.from_,
        row.to,
        row.group_by,
        row.key,
        row.name,
        row.published,
        row.external_validation_denominator,
        MappingProxyType(outcomes),
        row.code_changed.count,
        row.post_merge.judged,
        MappingProxyType(post_merge),
        tuple(row.limitations),
    )
