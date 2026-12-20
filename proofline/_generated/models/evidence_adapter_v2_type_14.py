from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EvidenceAdapterV2Type14")


@_attrs_define
class EvidenceAdapterV2Type14:
    """
    Attributes:
        aws_connection_id (UUID):
        id (UUID):
        kind (Literal['AWS_ELBV2_EXPLICIT']):
        region (str):
        target_groups (list[str]):
        load_balancers (list[str] | Unset):
    """

    aws_connection_id: UUID
    id: UUID
    kind: Literal["AWS_ELBV2_EXPLICIT"]
    region: str
    target_groups: list[str]
    load_balancers: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        id = str(self.id)

        kind = self.kind

        region = self.region

        target_groups = self.target_groups

        load_balancers: list[str] | Unset = UNSET
        if not isinstance(self.load_balancers, Unset):
            load_balancers = self.load_balancers

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "id": id,
                "kind": kind,
                "region": region,
                "target_groups": target_groups,
            }
        )
        if load_balancers is not UNSET:
            field_dict["load_balancers"] = load_balancers

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_ELBV2_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_ELBV2_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_ELBV2_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        target_groups = cast(list[str], d.pop("target_groups"))

        load_balancers = cast(list[str], d.pop("load_balancers", UNSET))

        evidence_adapter_v2_type_14 = cls(
            aws_connection_id=aws_connection_id,
            id=id,
            kind=kind,
            region=region,
            target_groups=target_groups,
            load_balancers=load_balancers,
        )

        evidence_adapter_v2_type_14.additional_properties = d
        return evidence_adapter_v2_type_14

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
