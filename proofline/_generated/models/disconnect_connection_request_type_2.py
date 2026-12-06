from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DisconnectConnectionRequestType2")


@_attrs_define
class DisconnectConnectionRequestType2:
    """
    Attributes:
        provider (Literal['AZURE']):
    """

    provider: Literal["AZURE"]

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = cast(Literal["AZURE"], d.pop("provider"))
        if provider != "AZURE":
            raise ValueError(f"provider must match const 'AZURE', got '{provider}'")

        disconnect_connection_request_type_2 = cls(
            provider=provider,
        )

        return disconnect_connection_request_type_2
