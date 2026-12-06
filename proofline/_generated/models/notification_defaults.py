from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.notification_default import NotificationDefault


T = TypeVar("T", bound="NotificationDefaults")


@_attrs_define
class NotificationDefaults:
    """The organization's inbox defaults.

    Attributes:
        defaults (list[NotificationDefault]): Every kind whose inbox default an organization can set, in catalog order.
        revision (str): The opaque revision of these defaults, also sent as the strong `ETag`.
             Send it quoted as `If-Match` on a patch.
    """

    defaults: list[NotificationDefault]
    revision: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        defaults = []
        for defaults_item_data in self.defaults:
            defaults_item = defaults_item_data.to_dict()
            defaults.append(defaults_item)

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "defaults": defaults,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_default import NotificationDefault  # noqa: PLC0415

        d = dict(src_dict)
        defaults = []
        _defaults = d.pop("defaults")
        for defaults_item_data in _defaults:
            defaults_item = NotificationDefault.from_dict(defaults_item_data)

            defaults.append(defaults_item)

        revision = d.pop("revision")

        notification_defaults = cls(
            defaults=defaults,
            revision=revision,
        )

        notification_defaults.additional_properties = d
        return notification_defaults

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
