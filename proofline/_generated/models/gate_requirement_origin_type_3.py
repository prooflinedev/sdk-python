from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gate_requirement_inventory import GateRequirementInventory


T = TypeVar("T", bound="GateRequirementOriginType3")


@_attrs_define
class GateRequirementOriginType3:
    """The running service in Kian's inventory, with no source that states the
    requirement.

       Attributes:
           inventory (GateRequirementInventory): The Kian view that satisfied a proposed requirement when it was
                proposed, with each collection the answer read, by content digest, and
                each record it cited.
           kind (Literal['INVENTORY']):
    """

    inventory: GateRequirementInventory
    kind: Literal["INVENTORY"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        inventory = self.inventory.to_dict()

        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "inventory": inventory,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_inventory import GateRequirementInventory  # noqa: PLC0415

        d = dict(src_dict)
        inventory = GateRequirementInventory.from_dict(d.pop("inventory"))

        kind = cast(Literal["INVENTORY"], d.pop("kind"))
        if kind != "INVENTORY":
            raise ValueError(f"kind must match const 'INVENTORY', got '{kind}'")

        gate_requirement_origin_type_3 = cls(
            inventory=inventory,
            kind=kind,
        )

        gate_requirement_origin_type_3.additional_properties = d
        return gate_requirement_origin_type_3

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
