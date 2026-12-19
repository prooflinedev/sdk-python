from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RevokedScanTicketAuthorization")


@_attrs_define
class RevokedScanTicketAuthorization:
    """Confirmation that one repository's retained scan ticket authorization was revoked.

    Attributes:
        repository_id (UUID):
        revoked (bool):
    """

    repository_id: UUID
    revoked: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository_id = str(self.repository_id)

        revoked = self.revoked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repository_id": repository_id,
                "revoked": revoked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository_id = UUID(d.pop("repository_id"))

        revoked = d.pop("revoked")

        revoked_scan_ticket_authorization = cls(
            repository_id=repository_id,
            revoked=revoked,
        )

        revoked_scan_ticket_authorization.additional_properties = d
        return revoked_scan_ticket_authorization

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
