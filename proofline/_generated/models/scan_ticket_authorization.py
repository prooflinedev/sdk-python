from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ScanTicketAuthorization")


@_attrs_define
class ScanTicketAuthorization:
    """
    Attributes:
        github_repository_id (int):
        granted_at (datetime.datetime):
        granted_by_login (str):
        id (UUID):
        repository_full_name (str): Display metadata at read time; the grant names the stable IDs.
        repository_id (UUID):
        granted_by_name (None | str | Unset): The grantor's GitHub profile name, when they set one.
    """

    github_repository_id: int
    granted_at: datetime.datetime
    granted_by_login: str
    id: UUID
    repository_full_name: str
    repository_id: UUID
    granted_by_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        github_repository_id = self.github_repository_id

        granted_at = self.granted_at.isoformat()

        granted_by_login = self.granted_by_login

        id = str(self.id)

        repository_full_name = self.repository_full_name

        repository_id = str(self.repository_id)

        granted_by_name: None | str | Unset
        if isinstance(self.granted_by_name, Unset):
            granted_by_name = UNSET
        else:
            granted_by_name = self.granted_by_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "github_repository_id": github_repository_id,
                "granted_at": granted_at,
                "granted_by_login": granted_by_login,
                "id": id,
                "repository_full_name": repository_full_name,
                "repository_id": repository_id,
            }
        )
        if granted_by_name is not UNSET:
            field_dict["granted_by_name"] = granted_by_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_repository_id = d.pop("github_repository_id")

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        granted_by_login = d.pop("granted_by_login")

        id = UUID(d.pop("id"))

        repository_full_name = d.pop("repository_full_name")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_granted_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        granted_by_name = _parse_granted_by_name(d.pop("granted_by_name", UNSET))

        scan_ticket_authorization = cls(
            github_repository_id=github_repository_id,
            granted_at=granted_at,
            granted_by_login=granted_by_login,
            id=id,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            granted_by_name=granted_by_name,
        )

        scan_ticket_authorization.additional_properties = d
        return scan_ticket_authorization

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
