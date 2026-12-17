from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_account_grant_access import ServiceAccountGrantAccess

T = TypeVar("T", bound="ServiceAccountRepositoryAccess")


@_attrs_define
class ServiceAccountRepositoryAccess:
    """
    Attributes:
        access (ServiceAccountGrantAccess): What a grant admits. `WRITE` also admits review requests and reruns, and
             needs the granting administrator's own write access to the repository.
        id (UUID):
        repository_id (UUID):
    """

    access: ServiceAccountGrantAccess
    id: UUID
    repository_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access = self.access.value

        id = str(self.id)

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "access": access,
                "id": id,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        access = ServiceAccountGrantAccess(d.pop("access"))

        id = UUID(d.pop("id"))

        repository_id = UUID(d.pop("repository_id"))

        service_account_repository_access = cls(
            access=access,
            id=id,
            repository_id=repository_id,
        )

        service_account_repository_access.additional_properties = d
        return service_account_repository_access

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
