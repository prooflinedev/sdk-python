from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="PersonalNotificationEmailPatch")


@_attrs_define
class PersonalNotificationEmailPatch:
    """
    Attributes:
        email (None | str): The mailbox verified for this organization, or null to remove the route.
    """

    email: None | str

    def to_dict(self) -> dict[str, Any]:
        email: None | str
        email = self.email

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        personal_notification_email_patch = cls(
            email=email,
        )

        return personal_notification_email_patch
