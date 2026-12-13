from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DisconnectConnectionRequestType4")


@_attrs_define
class DisconnectConnectionRequestType4:
    """
    Attributes:
        provider (Literal['SENTRY']):
    """

    provider: Literal["SENTRY"]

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
        provider = cast(Literal["SENTRY"], d.pop("provider"))
        if provider != "SENTRY":
            raise ValueError(f"provider must match const 'SENTRY', got '{provider}'")

        disconnect_connection_request_type_4 = cls(
            provider=provider,
        )

        return disconnect_connection_request_type_4
