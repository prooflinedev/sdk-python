from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.service_account_grant_access import ServiceAccountGrantAccess
from ..types import UNSET, Unset

T = TypeVar("T", bound="NewGrant")


@_attrs_define
class NewGrant:
    """
    Attributes:
        repository_id (UUID):
        access (ServiceAccountGrantAccess | Unset): What a grant admits. `WRITE` also admits review requests and reruns,
            and
             needs the granting administrator's own write access to the repository. Default: ServiceAccountGrantAccess.READ.
    """

    repository_id: UUID
    access: ServiceAccountGrantAccess | Unset = ServiceAccountGrantAccess.READ

    def to_dict(self) -> dict[str, Any]:
        repository_id = str(self.repository_id)

        access: str | Unset = UNSET
        if not isinstance(self.access, Unset):
            access = self.access.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "repository_id": repository_id,
            }
        )
        if access is not UNSET:
            field_dict["access"] = access

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository_id = UUID(d.pop("repository_id"))

        _access = d.pop("access", UNSET)
        access: ServiceAccountGrantAccess | Unset
        if isinstance(_access, Unset):
            access = UNSET
        else:
            access = ServiceAccountGrantAccess(_access)

        new_grant = cls(
            repository_id=repository_id,
            access=access,
        )

        return new_grant
