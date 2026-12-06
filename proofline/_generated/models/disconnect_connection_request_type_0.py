from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DisconnectConnectionRequestType0")


@_attrs_define
class DisconnectConnectionRequestType0:
    """
    Attributes:
        confirmation (str): Resource name shown in the AWS removal preview.
        provider (Literal['AWS']):
        provider_cleanup_acknowledged (bool): Must be true to acknowledge that the customer removes the AWS role.
    """

    confirmation: str
    provider: Literal["AWS"]
    provider_cleanup_acknowledged: bool

    def to_dict(self) -> dict[str, Any]:
        confirmation = self.confirmation

        provider = self.provider

        provider_cleanup_acknowledged = self.provider_cleanup_acknowledged

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "confirmation": confirmation,
                "provider": provider,
                "provider_cleanup_acknowledged": provider_cleanup_acknowledged,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmation = d.pop("confirmation")

        provider = cast(Literal["AWS"], d.pop("provider"))
        if provider != "AWS":
            raise ValueError(f"provider must match const 'AWS', got '{provider}'")

        provider_cleanup_acknowledged = d.pop("provider_cleanup_acknowledged")

        disconnect_connection_request_type_0 = cls(
            confirmation=confirmation,
            provider=provider,
            provider_cleanup_acknowledged=provider_cleanup_acknowledged,
        )

        return disconnect_connection_request_type_0
