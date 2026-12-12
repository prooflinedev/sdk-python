from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.scan_ticket_authorization import ScanTicketAuthorization


T = TypeVar("T", bound="RepositoryScanTicketAuthorization")


@_attrs_define
class RepositoryScanTicketAuthorization:
    """
    Attributes:
        repository_id (UUID):
        authorization (None | ScanTicketAuthorization | Unset): The retained authorization, which an authorized
            administrator can read or revoke, or null when none is saved. Proofline no longer grants new environment check
            ticket authorizations or files tickets from them.
    """

    repository_id: UUID
    authorization: None | ScanTicketAuthorization | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.scan_ticket_authorization import ScanTicketAuthorization  # noqa: PLC0415

        repository_id = str(self.repository_id)

        authorization: dict[str, Any] | None | Unset
        if isinstance(self.authorization, Unset):
            authorization = UNSET
        elif isinstance(self.authorization, ScanTicketAuthorization):
            authorization = self.authorization.to_dict()
        else:
            authorization = self.authorization

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repository_id": repository_id,
            }
        )
        if authorization is not UNSET:
            field_dict["authorization"] = authorization

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scan_ticket_authorization import ScanTicketAuthorization  # noqa: PLC0415

        d = dict(src_dict)
        repository_id = UUID(d.pop("repository_id"))

        def _parse_authorization(data: object) -> None | ScanTicketAuthorization | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                authorization_type_0 = ScanTicketAuthorization.from_dict(data)

                return authorization_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ScanTicketAuthorization | Unset, data)

        authorization = _parse_authorization(d.pop("authorization", UNSET))

        repository_scan_ticket_authorization = cls(
            repository_id=repository_id,
            authorization=authorization,
        )

        repository_scan_ticket_authorization.additional_properties = d
        return repository_scan_ticket_authorization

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
