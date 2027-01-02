from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ClosedReviewStarted")


@_attrs_define
class ClosedReviewStarted:
    """A private first review of a closed change, started or found through API v2.

    Attributes:
        environment_checked (bool): Always false: the review reads the code only.
        existing (bool): True when this change's recorded head already had one, which a repeated
             request returns.
        notice (str):
        private (bool): Always true: the review is never posted to the pull request or merge
             request.
        review_id (UUID):
    """

    environment_checked: bool
    existing: bool
    notice: str
    private: bool
    review_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment_checked = self.environment_checked

        existing = self.existing

        notice = self.notice

        private = self.private

        review_id = str(self.review_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment_checked": environment_checked,
                "existing": existing,
                "notice": notice,
                "private": private,
                "review_id": review_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment_checked = d.pop("environment_checked")

        existing = d.pop("existing")

        notice = d.pop("notice")

        private = d.pop("private")

        review_id = UUID(d.pop("review_id"))

        closed_review_started = cls(
            environment_checked=environment_checked,
            existing=existing,
            notice=notice,
            private=private,
            review_id=review_id,
        )

        closed_review_started.additional_properties = d
        return closed_review_started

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
