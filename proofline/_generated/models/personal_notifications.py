from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PersonalNotifications")


@_attrs_define
class PersonalNotifications:
    """
    Attributes:
        announcements_available (bool):
        product_announcements (bool):
        wording (str):
        wording_version (int):
    """

    announcements_available: bool
    product_announcements: bool
    wording: str
    wording_version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        announcements_available = self.announcements_available

        product_announcements = self.product_announcements

        wording = self.wording

        wording_version = self.wording_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "announcements_available": announcements_available,
                "product_announcements": product_announcements,
                "wording": wording,
                "wording_version": wording_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        announcements_available = d.pop("announcements_available")

        product_announcements = d.pop("product_announcements")

        wording = d.pop("wording")

        wording_version = d.pop("wording_version")

        personal_notifications = cls(
            announcements_available=announcements_available,
            product_announcements=product_announcements,
            wording=wording,
            wording_version=wording_version,
        )

        personal_notifications.additional_properties = d
        return personal_notifications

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
