from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gate_requirement_person import GateRequirementPerson


T = TypeVar("T", bound="GateRequirementOriginType2")


@_attrs_define
class GateRequirementOriginType2:
    """The person who added the entry.

    Attributes:
        kind (Literal['PERSON']):
        person (GateRequirementPerson): A Proofline user, by stable id; the login and name are display metadata.
    """

    kind: Literal["PERSON"]
    person: GateRequirementPerson
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        person = self.person.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "person": person,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415

        d = dict(src_dict)
        kind = cast(Literal["PERSON"], d.pop("kind"))
        if kind != "PERSON":
            raise ValueError(f"kind must match const 'PERSON', got '{kind}'")

        person = GateRequirementPerson.from_dict(d.pop("person"))

        gate_requirement_origin_type_2 = cls(
            kind=kind,
            person=person,
        )

        gate_requirement_origin_type_2.additional_properties = d
        return gate_requirement_origin_type_2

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
