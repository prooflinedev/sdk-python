from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeliveryStallThresholdRequest")


@_attrs_define
class DeliveryStallThresholdRequest:
    """
    Attributes:
        threshold_minutes (int): From 30 minutes to one week.
    """

    threshold_minutes: int

    def to_dict(self) -> dict[str, Any]:
        threshold_minutes = self.threshold_minutes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "threshold_minutes": threshold_minutes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        threshold_minutes = d.pop("threshold_minutes")

        delivery_stall_threshold_request = cls(
            threshold_minutes=threshold_minutes,
        )

        return delivery_stall_threshold_request
