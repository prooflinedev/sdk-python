from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="InventoryAccessNeed")


@_attrs_define
class InventoryAccessNeed:
    """The refused inventory reads of one cloud connection that an environment
    uses.

       Attributes:
           cloud_connection_id (UUID):
           resource_types (list[str]): The refused AWS inventory types the environment uses, by the names
                the connection's inventory gives them: those a feature turned on for
                it needs and those a recent investigation or deploy check could not
                read. Empty for a Google Cloud connection, every refused read of
                which needs repair.
    """

    cloud_connection_id: UUID
    resource_types: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloud_connection_id = str(self.cloud_connection_id)

        resource_types = self.resource_types

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cloud_connection_id": cloud_connection_id,
                "resource_types": resource_types,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cloud_connection_id = UUID(d.pop("cloud_connection_id"))

        resource_types = cast(list[str], d.pop("resource_types"))

        inventory_access_need = cls(
            cloud_connection_id=cloud_connection_id,
            resource_types=resource_types,
        )

        inventory_access_need.additional_properties = d
        return inventory_access_need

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
