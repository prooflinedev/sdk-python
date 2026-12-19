from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.gate_requirement_ingress import GateRequirementIngress

T = TypeVar("T", bound="GateRequirementType1")


@_attrs_define
class GateRequirementType1:
    """`network`: the Cloud Run service's ingress setting.

    Attributes:
        ingress (GateRequirementIngress): Cloud Run v2 `Service.ingress`.
        kind (Literal['INGRESS']):
    """

    ingress: GateRequirementIngress
    kind: Literal["INGRESS"]

    def to_dict(self) -> dict[str, Any]:
        ingress = self.ingress.value

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ingress": ingress,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ingress = GateRequirementIngress(d.pop("ingress"))

        kind = cast(Literal["INGRESS"], d.pop("kind"))
        if kind != "INGRESS":
            raise ValueError(f"kind must match const 'INGRESS', got '{kind}'")

        gate_requirement_type_1 = cls(
            ingress=ingress,
            kind=kind,
        )

        return gate_requirement_type_1
