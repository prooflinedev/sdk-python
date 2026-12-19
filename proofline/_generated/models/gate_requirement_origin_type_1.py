from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gate_requirement_citation import GateRequirementCitation
    from ..models.gate_requirement_inventory import GateRequirementInventory


T = TypeVar("T", bound="GateRequirementOriginType1")


@_attrs_define
class GateRequirementOriginType1:
    """The default branch at the first complete inventory.

    Attributes:
        citations (list[GateRequirementCitation]):
        commit_sha (str):
        inventory (GateRequirementInventory): The Kian view that satisfied a proposed requirement when it was
             proposed, with each collection the answer read, by content digest, and
             each record it cited.
        kind (Literal['DEFAULT_BRANCH']):
    """

    citations: list[GateRequirementCitation]
    commit_sha: str
    inventory: GateRequirementInventory
    kind: Literal["DEFAULT_BRANCH"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        citations = []
        for citations_item_data in self.citations:
            citations_item = citations_item_data.to_dict()
            citations.append(citations_item)

        commit_sha = self.commit_sha

        inventory = self.inventory.to_dict()

        kind = self.kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "citations": citations,
                "commit_sha": commit_sha,
                "inventory": inventory,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_citation import GateRequirementCitation  # noqa: PLC0415
        from ..models.gate_requirement_inventory import GateRequirementInventory  # noqa: PLC0415

        d = dict(src_dict)
        citations = []
        _citations = d.pop("citations")
        for citations_item_data in _citations:
            citations_item = GateRequirementCitation.from_dict(citations_item_data)

            citations.append(citations_item)

        commit_sha = d.pop("commit_sha")

        inventory = GateRequirementInventory.from_dict(d.pop("inventory"))

        kind = cast(Literal["DEFAULT_BRANCH"], d.pop("kind"))
        if kind != "DEFAULT_BRANCH":
            raise ValueError(f"kind must match const 'DEFAULT_BRANCH', got '{kind}'")

        gate_requirement_origin_type_1 = cls(
            citations=citations,
            commit_sha=commit_sha,
            inventory=inventory,
            kind=kind,
        )

        gate_requirement_origin_type_1.additional_properties = d
        return gate_requirement_origin_type_1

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
