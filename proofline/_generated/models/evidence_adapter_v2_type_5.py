from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EvidenceAdapterV2Type5")


@_attrs_define
class EvidenceAdapterV2Type5:
    """
    Attributes:
        aws_connection_id (UUID):
        clusters (list[str]):
        id (UUID):
        kind (Literal['AWS_RDS_EXPLICIT']):
        region (str):
        instances (list[str] | Unset):
    """

    aws_connection_id: UUID
    clusters: list[str]
    id: UUID
    kind: Literal["AWS_RDS_EXPLICIT"]
    region: str
    instances: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        clusters = self.clusters

        id = str(self.id)

        kind = self.kind

        region = self.region

        instances: list[str] | Unset = UNSET
        if not isinstance(self.instances, Unset):
            instances = self.instances

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "clusters": clusters,
                "id": id,
                "kind": kind,
                "region": region,
            }
        )
        if instances is not UNSET:
            field_dict["instances"] = instances

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        clusters = cast(list[str], d.pop("clusters"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_RDS_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_RDS_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_RDS_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        instances = cast(list[str], d.pop("instances", UNSET))

        evidence_adapter_v2_type_5 = cls(
            aws_connection_id=aws_connection_id,
            clusters=clusters,
            id=id,
            kind=kind,
            region=region,
            instances=instances,
        )

        evidence_adapter_v2_type_5.additional_properties = d
        return evidence_adapter_v2_type_5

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
