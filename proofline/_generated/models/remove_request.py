from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="RemoveRequest")


@_attrs_define
class RemoveRequest:
    """
    Attributes:
        confirmation (str):
        provider_cleanup_acknowledged (bool):
    """

    confirmation: str
    provider_cleanup_acknowledged: bool

    def to_dict(self) -> dict[str, Any]:
        confirmation = self.confirmation

        provider_cleanup_acknowledged = self.provider_cleanup_acknowledged

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "confirmation": confirmation,
                "provider_cleanup_acknowledged": provider_cleanup_acknowledged,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmation = d.pop("confirmation")

        provider_cleanup_acknowledged = d.pop("provider_cleanup_acknowledged")

        remove_request = cls(
            confirmation=confirmation,
            provider_cleanup_acknowledged=provider_cleanup_acknowledged,
        )

        return remove_request
