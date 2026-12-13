from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.disconnect_provider import DisconnectProvider

T = TypeVar("T", bound="DisconnectReceiptType0")


@_attrs_define
class DisconnectReceiptType0:
    """
    Attributes:
        connection_id (UUID): ID of the disconnected connection or shared installation.
        provider (DisconnectProvider):
        status (Literal['DISCONNECTED']):
    """

    connection_id: UUID
    provider: DisconnectProvider
    status: Literal["DISCONNECTED"]

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        provider = self.provider.value

        status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "provider": provider,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        provider = DisconnectProvider(d.pop("provider"))

        status = cast(Literal["DISCONNECTED"], d.pop("status"))
        if status != "DISCONNECTED":
            raise ValueError(f"status must match const 'DISCONNECTED', got '{status}'")

        disconnect_receipt_type_0 = cls(
            connection_id=connection_id,
            provider=provider,
            status=status,
        )

        return disconnect_receipt_type_0
