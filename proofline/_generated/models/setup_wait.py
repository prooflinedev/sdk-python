from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SetupWait")


@_attrs_define
class SetupWait:
    """The age and the server's estimate of a setup that waits on Proofline.

    Attributes:
        expected_within_seconds (int): How long this wait usually takes, measured from the subject's history
             where it has one.
        since (datetime.datetime): When the wait began, from the blocker's own record.
    """

    expected_within_seconds: int
    since: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expected_within_seconds = self.expected_within_seconds

        since = self.since.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expected_within_seconds": expected_within_seconds,
                "since": since,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_within_seconds = d.pop("expected_within_seconds")

        since = datetime.datetime.fromisoformat(d.pop("since"))

        setup_wait = cls(
            expected_within_seconds=expected_within_seconds,
            since=since,
        )

        setup_wait.additional_properties = d
        return setup_wait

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
