from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PersonalNotificationsUpdate")


@_attrs_define
class PersonalNotificationsUpdate:
    """
    Attributes:
        product_announcements (bool):
        wording_version (int): The version returned with the wording the person saw.
    """

    product_announcements: bool
    wording_version: int

    def to_dict(self) -> dict[str, Any]:
        product_announcements = self.product_announcements

        wording_version = self.wording_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "product_announcements": product_announcements,
                "wording_version": wording_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        product_announcements = d.pop("product_announcements")

        wording_version = d.pop("wording_version")

        personal_notifications_update = cls(
            product_announcements=product_announcements,
            wording_version=wording_version,
        )

        return personal_notifications_update
