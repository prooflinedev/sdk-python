from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GateRequirementInventoryRecord")


@_attrs_define
class GateRequirementInventoryRecord:
    """One Kian record a proposal cites: its collection, table and id, and its
    stored digest.

       Attributes:
           collection (UUID):
           digest (str):
           id (UUID):
           table (str):
    """

    collection: UUID
    digest: str
    id: UUID
    table: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        collection = str(self.collection)

        digest = self.digest

        id = str(self.id)

        table = self.table

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "collection": collection,
                "digest": digest,
                "id": id,
                "table": table,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        collection = UUID(d.pop("collection"))

        digest = d.pop("digest")

        id = UUID(d.pop("id"))

        table = d.pop("table")

        gate_requirement_inventory_record = cls(
            collection=collection,
            digest=digest,
            id=id,
            table=table,
        )

        gate_requirement_inventory_record.additional_properties = d
        return gate_requirement_inventory_record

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
