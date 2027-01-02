from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingDevelopers")


@_attrs_define
class OnboardingDevelopers:
    """What setup knows about who Proofline reviews.

    New hosted organizations assign developer seats automatically by default.
    When the effective review model uses the organization's own provider key,
    human authors can receive Free tier code reviews on pull requests and
    merge requests without a seat unless an administrator removed theirs.
    These model calls spend no Proofline credits.

       Attributes:
           seated (int): Developers holding a seat in this organization.
           unseated_with_open_pull_requests (int): Authors, bots aside, who hold no seat and have an open pull request
                that is reviewed only once someone assigns them one. The seat blocker
                counts the same authors.
           visited (bool): The question was answered: a seat is assigned, or an administrator
                skipped the step. Never true because nobody has been observed. The
                finish route reads it to refuse for the reason that actually failed.
           skipped_at (datetime.datetime | None | Unset): When an administrator chose to finish with no seat assigned.
    """

    seated: int
    unseated_with_open_pull_requests: int
    visited: bool
    skipped_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        seated = self.seated

        unseated_with_open_pull_requests = self.unseated_with_open_pull_requests

        visited = self.visited

        skipped_at: None | str | Unset
        if isinstance(self.skipped_at, Unset):
            skipped_at = UNSET
        elif isinstance(self.skipped_at, datetime.datetime):
            skipped_at = self.skipped_at.isoformat()
        else:
            skipped_at = self.skipped_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "seated": seated,
                "unseated_with_open_pull_requests": unseated_with_open_pull_requests,
                "visited": visited,
            }
        )
        if skipped_at is not UNSET:
            field_dict["skipped_at"] = skipped_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        seated = d.pop("seated")

        unseated_with_open_pull_requests = d.pop("unseated_with_open_pull_requests")

        visited = d.pop("visited")

        def _parse_skipped_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                skipped_at_type_0 = datetime.datetime.fromisoformat(data)

                return skipped_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        skipped_at = _parse_skipped_at(d.pop("skipped_at", UNSET))

        onboarding_developers = cls(
            seated=seated,
            unseated_with_open_pull_requests=unseated_with_open_pull_requests,
            visited=visited,
            skipped_at=skipped_at,
        )

        onboarding_developers.additional_properties = d
        return onboarding_developers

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
