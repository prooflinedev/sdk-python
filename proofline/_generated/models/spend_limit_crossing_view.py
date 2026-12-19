from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SpendLimitCrossingView")


@_attrs_define
class SpendLimitCrossingView:
    """
    Attributes:
        crossed_at (datetime.datetime):
        threshold_percent (int): The percentage of the limit the charge passed.
    """

    crossed_at: datetime.datetime
    threshold_percent: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        crossed_at = self.crossed_at.isoformat()

        threshold_percent = self.threshold_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "crossed_at": crossed_at,
                "threshold_percent": threshold_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        crossed_at = datetime.datetime.fromisoformat(d.pop("crossed_at"))

        threshold_percent = d.pop("threshold_percent")

        spend_limit_crossing_view = cls(
            crossed_at=crossed_at,
            threshold_percent=threshold_percent,
        )

        spend_limit_crossing_view.additional_properties = d
        return spend_limit_crossing_view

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
