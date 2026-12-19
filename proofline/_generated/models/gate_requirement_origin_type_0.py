from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gate_requirement_citation import GateRequirementCitation
    from ..models.gate_requirement_inventory import GateRequirementInventory


T = TypeVar("T", bound="GateRequirementOriginType0")


@_attrs_define
class GateRequirementOriginType0:
    """A supported requirement of the review's derivation, with the lines it
    cites at the derived commit.

       Attributes:
           citations (list[GateRequirementCitation]):
           commit_sha (str):
           kind (Literal['DERIVATION']):
           review_id (UUID):
           inventory (GateRequirementInventory | None | Unset): What the proposal rests on in Kian's inventory, when the
               review's
                assessment found its pinned view already satisfies the requirement.
           pull_request_number (int | None | Unset): The pull request the review checked. Absent for a review of a
                commit outside a pull request.
    """

    citations: list[GateRequirementCitation]
    commit_sha: str
    kind: Literal["DERIVATION"]
    review_id: UUID
    inventory: GateRequirementInventory | None | Unset = UNSET
    pull_request_number: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_requirement_inventory import GateRequirementInventory  # noqa: PLC0415

        citations = []
        for citations_item_data in self.citations:
            citations_item = citations_item_data.to_dict()
            citations.append(citations_item)

        commit_sha = self.commit_sha

        kind = self.kind

        review_id = str(self.review_id)

        inventory: dict[str, Any] | None | Unset
        if isinstance(self.inventory, Unset):
            inventory = UNSET
        elif isinstance(self.inventory, GateRequirementInventory):
            inventory = self.inventory.to_dict()
        else:
            inventory = self.inventory

        pull_request_number: int | None | Unset
        if isinstance(self.pull_request_number, Unset):
            pull_request_number = UNSET
        else:
            pull_request_number = self.pull_request_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "citations": citations,
                "commit_sha": commit_sha,
                "kind": kind,
                "review_id": review_id,
            }
        )
        if inventory is not UNSET:
            field_dict["inventory"] = inventory
        if pull_request_number is not UNSET:
            field_dict["pull_request_number"] = pull_request_number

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

        kind = cast(Literal["DERIVATION"], d.pop("kind"))
        if kind != "DERIVATION":
            raise ValueError(f"kind must match const 'DERIVATION', got '{kind}'")

        review_id = UUID(d.pop("review_id"))

        def _parse_inventory(data: object) -> GateRequirementInventory | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                inventory_type_0 = GateRequirementInventory.from_dict(data)

                return inventory_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateRequirementInventory | None | Unset, data)

        inventory = _parse_inventory(d.pop("inventory", UNSET))

        def _parse_pull_request_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pull_request_number = _parse_pull_request_number(d.pop("pull_request_number", UNSET))

        gate_requirement_origin_type_0 = cls(
            citations=citations,
            commit_sha=commit_sha,
            kind=kind,
            review_id=review_id,
            inventory=inventory,
            pull_request_number=pull_request_number,
        )

        gate_requirement_origin_type_0.additional_properties = d
        return gate_requirement_origin_type_0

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
