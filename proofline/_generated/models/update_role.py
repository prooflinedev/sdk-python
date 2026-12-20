from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.organization_permission import OrganizationPermission

T = TypeVar("T", bound="UpdateRole")


@_attrs_define
class UpdateRole:
    """
    Attributes:
        archived (bool):
        capabilities (list[OrganizationPermission]):
        display_name (str):
        expected_version (int):
    """

    archived: bool
    capabilities: list[OrganizationPermission]
    display_name: str
    expected_version: int

    def to_dict(self) -> dict[str, Any]:
        archived = self.archived

        capabilities = []
        for capabilities_item_data in self.capabilities:
            capabilities_item = capabilities_item_data.value
            capabilities.append(capabilities_item)

        display_name = self.display_name

        expected_version = self.expected_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "archived": archived,
                "capabilities": capabilities,
                "display_name": display_name,
                "expected_version": expected_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        archived = d.pop("archived")

        capabilities = []
        _capabilities = d.pop("capabilities")
        for capabilities_item_data in _capabilities:
            capabilities_item = OrganizationPermission(capabilities_item_data)

            capabilities.append(capabilities_item)

        display_name = d.pop("display_name")

        expected_version = d.pop("expected_version")

        update_role = cls(
            archived=archived,
            capabilities=capabilities,
            display_name=display_name,
            expected_version=expected_version,
        )

        return update_role
