from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.verification_provider import VerificationProvider

T = TypeVar("T", bound="VerifyConnectionRequest")


@_attrs_define
class VerifyConnectionRequest:
    """The organization comes from the authorized path. The provider and ID select
    its recorded connection, which owns all account and credential coordinates.

       Attributes:
           connection_id (UUID):
           provider (VerificationProvider):
    """

    connection_id: UUID
    provider: VerificationProvider

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        provider = self.provider.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "provider": provider,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        provider = VerificationProvider(d.pop("provider"))

        verify_connection_request = cls(
            connection_id=connection_id,
            provider=provider,
        )

        return verify_connection_request
