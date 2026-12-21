from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.stopped_review_outcome import StoppedReviewOutcome

T = TypeVar("T", bound="StoppedFirstReview")


@_attrs_define
class StoppedFirstReview:
    """A customer pull request review that ended before any completed: which
    review, so the customer can open it under Reviews, and how it ended.

       Attributes:
           ended_at (datetime.datetime):
           outcome (StoppedReviewOutcome): How a customer's first pull request review ended without completing.
           review_id (UUID):
    """

    ended_at: datetime.datetime
    outcome: StoppedReviewOutcome
    review_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ended_at = self.ended_at.isoformat()

        outcome = self.outcome.value

        review_id = str(self.review_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ended_at": ended_at,
                "outcome": outcome,
                "review_id": review_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ended_at = datetime.datetime.fromisoformat(d.pop("ended_at"))

        outcome = StoppedReviewOutcome(d.pop("outcome"))

        review_id = UUID(d.pop("review_id"))

        stopped_first_review = cls(
            ended_at=ended_at,
            outcome=outcome,
            review_id=review_id,
        )

        stopped_first_review.additional_properties = d
        return stopped_first_review

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
