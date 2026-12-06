from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PersonalNotificationChoice")


@_attrs_define
class PersonalNotificationChoice:
    """
    Attributes:
        available (bool): Whether this person can choose to enable this kind on this channel now.
        default (bool): The choice inherited when this person has no override.
        enabled (bool): The resolved personal choice. A saved email opt-in stays visible for withdrawal.
        override (bool | None): The person's explicit choice, or null when the default applies.
    """

    available: bool
    default: bool
    enabled: bool
    override: bool | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available = self.available

        default = self.default

        enabled = self.enabled

        override: bool | None
        override = self.override

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "available": available,
                "default": default,
                "enabled": enabled,
                "override": override,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        available = d.pop("available")

        default = d.pop("default")

        enabled = d.pop("enabled")

        def _parse_override(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        override = _parse_override(d.pop("override"))

        personal_notification_choice = cls(
            available=available,
            default=default,
            enabled=enabled,
            override=override,
        )

        personal_notification_choice.additional_properties = d
        return personal_notification_choice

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
