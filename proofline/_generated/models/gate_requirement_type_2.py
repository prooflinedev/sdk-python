from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.gate_requirement_vpc_egress import GateRequirementVpcEgress

T = TypeVar("T", bound="GateRequirementType2")


@_attrs_define
class GateRequirementType2:
    """`network`: the Cloud Run service's VPC egress setting.

    Attributes:
        kind (Literal['VPC_EGRESS']):
        vpc_egress (GateRequirementVpcEgress): Cloud Run v2 `VpcAccess.egress`.
    """

    kind: Literal["VPC_EGRESS"]
    vpc_egress: GateRequirementVpcEgress

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        vpc_egress = self.vpc_egress.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "vpc_egress": vpc_egress,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["VPC_EGRESS"], d.pop("kind"))
        if kind != "VPC_EGRESS":
            raise ValueError(f"kind must match const 'VPC_EGRESS', got '{kind}'")

        vpc_egress = GateRequirementVpcEgress(d.pop("vpc_egress"))

        gate_requirement_type_2 = cls(
            kind=kind,
            vpc_egress=vpc_egress,
        )

        return gate_requirement_type_2
