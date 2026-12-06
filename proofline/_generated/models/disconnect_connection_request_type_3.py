from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DisconnectConnectionRequestType3")


@_attrs_define
class DisconnectConnectionRequestType3:
    """The organization's shared Slack installation.

    Attributes:
        provider (Literal['SLACK']):
    """

    provider: Literal["SLACK"]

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
        provider = cast(Literal["SLACK"], d.pop("provider"))
        if provider != "SLACK":
            raise ValueError(f"provider must match const 'SLACK', got '{provider}'")

        disconnect_connection_request_type_3 = cls(
            provider=provider,
        )

        return disconnect_connection_request_type_3
