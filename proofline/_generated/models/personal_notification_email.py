from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PersonalNotificationEmail")


@_attrs_define
class PersonalNotificationEmail:
    """
    Attributes:
        address (None | str): The verified address selected under the organization's current policy.
        addresses (list[str]): This person's verified addresses allowed by the organization's domain policy.
        routed (bool): Whether the person has chosen an explicit route for this organization.
    """

    address: None | str
    addresses: list[str]
    routed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        address: None | str
        address = self.address

        addresses = self.addresses

        routed = self.routed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "address": address,
                "addresses": addresses,
                "routed": routed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        address = _parse_address(d.pop("address"))

        addresses = cast(list[str], d.pop("addresses"))

        routed = d.pop("routed")

        personal_notification_email = cls(
            address=address,
            addresses=addresses,
            routed=routed,
        )

        personal_notification_email.additional_properties = d
        return personal_notification_email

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
