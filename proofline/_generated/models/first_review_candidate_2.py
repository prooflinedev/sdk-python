from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.first_review_title import FirstReviewTitle


T = TypeVar("T", bound="FirstReviewCandidate2")


@_attrs_define
class FirstReviewCandidate2:
    """
    Attributes:
        number (int):
        repository (str):
        title (FirstReviewTitle):
        updated_at (datetime.datetime):
    """

    number: int
    repository: str
    title: FirstReviewTitle
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        repository = self.repository

        title = self.title.to_dict()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "number": number,
                "repository": repository,
                "title": title,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.first_review_title import FirstReviewTitle  # noqa: PLC0415

        d = dict(src_dict)
        number = d.pop("number")

        repository = d.pop("repository")

        title = FirstReviewTitle.from_dict(d.pop("title"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        first_review_candidate_2 = cls(
            number=number,
            repository=repository,
            title=title,
            updated_at=updated_at,
        )

        first_review_candidate_2.additional_properties = d
        return first_review_candidate_2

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
