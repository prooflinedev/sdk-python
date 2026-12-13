from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.personal_notification_email import PersonalNotificationEmail
    from ..models.personal_notification_settings_choices import PersonalNotificationSettingsChoices


T = TypeVar("T", bound="PersonalNotificationSettings")


@_attrs_define
class PersonalNotificationSettings:
    """Your notification choices, email route and current revision for this organization.

    Attributes:
        choices (PersonalNotificationSettingsChoices): Effective delivery choices keyed by notification kind.
        email (PersonalNotificationEmail):
        revision (str):
    """

    choices: PersonalNotificationSettingsChoices
    email: PersonalNotificationEmail
    revision: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        choices = self.choices.to_dict()

        email = self.email.to_dict()

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "choices": choices,
                "email": email,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.personal_notification_email import PersonalNotificationEmail  # noqa: PLC0415
        from ..models.personal_notification_settings_choices import (
            PersonalNotificationSettingsChoices,  # noqa: PLC0415
        )

        d = dict(src_dict)
        choices = PersonalNotificationSettingsChoices.from_dict(d.pop("choices"))

        email = PersonalNotificationEmail.from_dict(d.pop("email"))

        revision = d.pop("revision")

        personal_notification_settings = cls(
            choices=choices,
            email=email,
            revision=revision,
        )

        personal_notification_settings.additional_properties = d
        return personal_notification_settings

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
