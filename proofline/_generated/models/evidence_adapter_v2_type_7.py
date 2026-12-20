from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type7")


@_attrs_define
class EvidenceAdapterV2Type7:
    """
    Attributes:
        aws_connection_id (UUID):
        buckets (list[str]):
        id (UUID):
        kind (Literal['AWS_S3_CONFIG_EXPLICIT']):
        region (str):
    """

    aws_connection_id: UUID
    buckets: list[str]
    id: UUID
    kind: Literal["AWS_S3_CONFIG_EXPLICIT"]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        buckets = self.buckets

        id = str(self.id)

        kind = self.kind

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "buckets": buckets,
                "id": id,
                "kind": kind,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        buckets = cast(list[str], d.pop("buckets"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_S3_CONFIG_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_S3_CONFIG_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_S3_CONFIG_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        evidence_adapter_v2_type_7 = cls(
            aws_connection_id=aws_connection_id,
            buckets=buckets,
            id=id,
            kind=kind,
            region=region,
        )

        evidence_adapter_v2_type_7.additional_properties = d
        return evidence_adapter_v2_type_7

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
