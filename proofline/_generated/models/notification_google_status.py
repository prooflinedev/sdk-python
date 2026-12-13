from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.notification_google_link import NotificationGoogleLink


T = TypeVar("T", bound="NotificationGoogleStatus")


@_attrs_define
class NotificationGoogleStatus:
    """
    Attributes:
        configured (bool):
        link (None | NotificationGoogleLink | Unset):
    """

    configured: bool
    link: None | NotificationGoogleLink | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_google_link import NotificationGoogleLink  # noqa: PLC0415

        configured = self.configured

        link: dict[str, Any] | None | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        elif isinstance(self.link, NotificationGoogleLink):
            link = self.link.to_dict()
        else:
            link = self.link

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "configured": configured,
            }
        )
        if link is not UNSET:
            field_dict["link"] = link

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_google_link import NotificationGoogleLink  # noqa: PLC0415

        d = dict(src_dict)
        configured = d.pop("configured")

        def _parse_link(data: object) -> None | NotificationGoogleLink | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                link_type_0 = NotificationGoogleLink.from_dict(data)

                return link_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotificationGoogleLink | Unset, data)

        link = _parse_link(d.pop("link", UNSET))

        notification_google_status = cls(
            configured=configured,
            link=link,
        )

        notification_google_status.additional_properties = d
        return notification_google_status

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
