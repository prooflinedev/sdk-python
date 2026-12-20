from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SlackSetupAvailability")


@_attrs_define
class SlackSetupAvailability:
    """
    Attributes:
        customer_app (bool):
        shared_app (bool):
    """

    customer_app: bool
    shared_app: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        customer_app = self.customer_app

        shared_app = self.shared_app

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "customer_app": customer_app,
                "shared_app": shared_app,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        customer_app = d.pop("customer_app")

        shared_app = d.pop("shared_app")

        slack_setup_availability = cls(
            customer_app=customer_app,
            shared_app=shared_app,
        )

        slack_setup_availability.additional_properties = d
        return slack_setup_availability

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
