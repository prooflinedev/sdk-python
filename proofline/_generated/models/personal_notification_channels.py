from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.personal_notification_choice import PersonalNotificationChoice


T = TypeVar("T", bound="PersonalNotificationChannels")


@_attrs_define
class PersonalNotificationChannels:
    """
    Attributes:
        email (PersonalNotificationChoice):
        inbox (PersonalNotificationChoice):
    """

    email: PersonalNotificationChoice
    inbox: PersonalNotificationChoice
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email.to_dict()

        inbox = self.inbox.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "EMAIL": email,
                "INBOX": inbox,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.personal_notification_choice import PersonalNotificationChoice  # noqa: PLC0415

        d = dict(src_dict)
        email = PersonalNotificationChoice.from_dict(d.pop("EMAIL"))

        inbox = PersonalNotificationChoice.from_dict(d.pop("INBOX"))

        personal_notification_channels = cls(
            email=email,
            inbox=inbox,
        )

        personal_notification_channels.additional_properties = d
        return personal_notification_channels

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
