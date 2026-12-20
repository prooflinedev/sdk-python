from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeliveryStallThreshold")


@_attrs_define
class DeliveryStallThreshold:
    """A threshold as one scope holds it.

    Attributes:
        inherited_minutes (int): The minutes that apply without this scope's own: the organization's
             threshold for an environment, else the 3-hour default.
        threshold_minutes (int | None | Unset): The minutes this scope chose. Absent when it inherits.
    """

    inherited_minutes: int
    threshold_minutes: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        inherited_minutes = self.inherited_minutes

        threshold_minutes: int | None | Unset
        if isinstance(self.threshold_minutes, Unset):
            threshold_minutes = UNSET
        else:
            threshold_minutes = self.threshold_minutes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "inherited_minutes": inherited_minutes,
            }
        )
        if threshold_minutes is not UNSET:
            field_dict["threshold_minutes"] = threshold_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        inherited_minutes = d.pop("inherited_minutes")

        def _parse_threshold_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        threshold_minutes = _parse_threshold_minutes(d.pop("threshold_minutes", UNSET))

        delivery_stall_threshold = cls(
            inherited_minutes=inherited_minutes,
            threshold_minutes=threshold_minutes,
        )

        delivery_stall_threshold.additional_properties = d
        return delivery_stall_threshold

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
