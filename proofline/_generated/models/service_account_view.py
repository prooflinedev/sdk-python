from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_grant_view import RepositoryGrantView


T = TypeVar("T", bound="ServiceAccountView")


@_attrs_define
class ServiceAccountView:
    """
    Attributes:
        created_at (datetime.datetime):
        created_by_login (str):
        description (str):
        id (UUID):
        name (str):
        repository_grants (list[RepositoryGrantView]): Active grants only; revoked grants stay in the audit trail.
        role_id (UUID):
        role_name (str):
        disabled_at (datetime.datetime | None | Unset):
    """

    created_at: datetime.datetime
    created_by_login: str
    description: str
    id: UUID
    name: str
    repository_grants: list[RepositoryGrantView]
    role_id: UUID
    role_name: str
    disabled_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        created_by_login = self.created_by_login

        description = self.description

        id = str(self.id)

        name = self.name

        repository_grants = []
        for repository_grants_item_data in self.repository_grants:
            repository_grants_item = repository_grants_item_data.to_dict()
            repository_grants.append(repository_grants_item)

        role_id = str(self.role_id)

        role_name = self.role_name

        disabled_at: None | str | Unset
        if isinstance(self.disabled_at, Unset):
            disabled_at = UNSET
        elif isinstance(self.disabled_at, datetime.datetime):
            disabled_at = self.disabled_at.isoformat()
        else:
            disabled_at = self.disabled_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "created_by_login": created_by_login,
                "description": description,
                "id": id,
                "name": name,
                "repository_grants": repository_grants,
                "role_id": role_id,
                "role_name": role_name,
            }
        )
        if disabled_at is not UNSET:
            field_dict["disabled_at"] = disabled_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_grant_view import RepositoryGrantView  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by_login = d.pop("created_by_login")

        description = d.pop("description")

        id = UUID(d.pop("id"))

        name = d.pop("name")

        repository_grants = []
        _repository_grants = d.pop("repository_grants")
        for repository_grants_item_data in _repository_grants:
            repository_grants_item = RepositoryGrantView.from_dict(repository_grants_item_data)

            repository_grants.append(repository_grants_item)

        role_id = UUID(d.pop("role_id"))

        role_name = d.pop("role_name")

        def _parse_disabled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disabled_at_type_0 = datetime.datetime.fromisoformat(data)

                return disabled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        disabled_at = _parse_disabled_at(d.pop("disabled_at", UNSET))

        service_account_view = cls(
            created_at=created_at,
            created_by_login=created_by_login,
            description=description,
            id=id,
            name=name,
            repository_grants=repository_grants,
            role_id=role_id,
            role_name=role_name,
            disabled_at=disabled_at,
        )

        service_account_view.additional_properties = d
        return service_account_view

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
