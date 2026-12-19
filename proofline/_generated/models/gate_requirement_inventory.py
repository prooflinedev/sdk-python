from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gate_requirement_inventory_collection import GateRequirementInventoryCollection
    from ..models.gate_requirement_inventory_record import GateRequirementInventoryRecord


T = TypeVar("T", bound="GateRequirementInventory")


@_attrs_define
class GateRequirementInventory:
    """The Kian view that satisfied a proposed requirement when it was
    proposed, with each collection the answer read, by content digest, and
    each record it cited.

       Attributes:
           collections (list[GateRequirementInventoryCollection]):
           proposer (str): The identity of the rule that kept the proposal.
           records (list[GateRequirementInventoryRecord]):
           view_digest (str):
           view_id (UUID):
    """

    collections: list[GateRequirementInventoryCollection]
    proposer: str
    records: list[GateRequirementInventoryRecord]
    view_digest: str
    view_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        collections = []
        for collections_item_data in self.collections:
            collections_item = collections_item_data.to_dict()
            collections.append(collections_item)

        proposer = self.proposer

        records = []
        for records_item_data in self.records:
            records_item = records_item_data.to_dict()
            records.append(records_item)

        view_digest = self.view_digest

        view_id = str(self.view_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "collections": collections,
                "proposer": proposer,
                "records": records,
                "view_digest": view_digest,
                "view_id": view_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_inventory_collection import (
            GateRequirementInventoryCollection,  # noqa: PLC0415
        )
        from ..models.gate_requirement_inventory_record import GateRequirementInventoryRecord  # noqa: PLC0415

        d = dict(src_dict)
        collections = []
        _collections = d.pop("collections")
        for collections_item_data in _collections:
            collections_item = GateRequirementInventoryCollection.from_dict(collections_item_data)

            collections.append(collections_item)

        proposer = d.pop("proposer")

        records = []
        _records = d.pop("records")
        for records_item_data in _records:
            records_item = GateRequirementInventoryRecord.from_dict(records_item_data)

            records.append(records_item)

        view_digest = d.pop("view_digest")

        view_id = UUID(d.pop("view_id"))

        gate_requirement_inventory = cls(
            collections=collections,
            proposer=proposer,
            records=records,
            view_digest=view_digest,
            view_id=view_id,
        )

        gate_requirement_inventory.additional_properties = d
        return gate_requirement_inventory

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
