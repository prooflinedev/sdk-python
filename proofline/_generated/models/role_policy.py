from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.organization_permission import OrganizationPermission

T = TypeVar("T", bound="RolePolicy")


@_attrs_define
class RolePolicy:
    """What a ROLE policy makes of one custom role in each organization it is
    applied to: the role under `key` is created or revised to these values,
    and is active either way.

       Attributes:
           capabilities (list[OrganizationPermission]):
           display_name (str):
           key (str):
    """

    capabilities: list[OrganizationPermission]
    display_name: str
    key: str

    def to_dict(self) -> dict[str, Any]:
        capabilities = []
        for capabilities_item_data in self.capabilities:
            capabilities_item = capabilities_item_data.value
            capabilities.append(capabilities_item)

        display_name = self.display_name

        key = self.key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "capabilities": capabilities,
                "display_name": display_name,
                "key": key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        capabilities = []
        _capabilities = d.pop("capabilities")
        for capabilities_item_data in _capabilities:
            capabilities_item = OrganizationPermission(capabilities_item_data)

            capabilities.append(capabilities_item)

        display_name = d.pop("display_name")

        key = d.pop("key")

        role_policy = cls(
            capabilities=capabilities,
            display_name=display_name,
            key=key,
        )

        return role_policy
