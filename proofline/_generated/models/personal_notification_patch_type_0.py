from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.notification_choice_change import NotificationChoiceChange


T = TypeVar("T", bound="PersonalNotificationPatchType0")


@_attrs_define
class PersonalNotificationPatchType0:
    """
    Attributes:
        change (NotificationChoiceChange): A change to one kind's choice on one channel.
    """

    change: NotificationChoiceChange

    def to_dict(self) -> dict[str, Any]:
        change = self.change.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "change": change,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_choice_change import NotificationChoiceChange  # noqa: PLC0415

        d = dict(src_dict)
        change = NotificationChoiceChange.from_dict(d.pop("change"))

        personal_notification_patch_type_0 = cls(
            change=change,
        )

        return personal_notification_patch_type_0
