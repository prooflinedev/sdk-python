from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.personal_notification_channels import PersonalNotificationChannels


T = TypeVar("T", bound="PersonalNotificationSettingsChoices")


@_attrs_define
class PersonalNotificationSettingsChoices:
    """Effective delivery choices keyed by notification kind."""

    additional_properties: dict[str, PersonalNotificationChannels] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.personal_notification_channels import PersonalNotificationChannels  # noqa: PLC0415

        d = dict(src_dict)
        personal_notification_settings_choices = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = PersonalNotificationChannels.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        personal_notification_settings_choices.additional_properties = additional_properties
        return personal_notification_settings_choices

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> PersonalNotificationChannels:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: PersonalNotificationChannels) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
