from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NewServiceAccount")


@_attrs_define
class NewServiceAccount:
    """
    Attributes:
        name (str):
        role_id (UUID):
        description (str | Unset):  Default: ''.
    """

    name: str
    role_id: UUID
    description: str | Unset = ""

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        role_id = str(self.role_id)

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "role_id": role_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        role_id = UUID(d.pop("role_id"))

        description = d.pop("description", UNSET)

        new_service_account = cls(
            name=name,
            role_id=role_id,
            description=description,
        )

        return new_service_account
