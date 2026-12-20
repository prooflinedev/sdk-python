from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type3")


@_attrs_define
class EvidenceAdapterV2Type3:
    """One EKS cluster in the connection's account and the adapter's region,
    and the 1 to 64 namespaces its administrator selected. The customer's
    grant covers exactly these namespaces; nothing outside them is read.

       Attributes:
           aws_connection_id (UUID):
           cluster_name (str):
           id (UUID):
           kind (Literal['AWS_EKS_EXPLICIT']):
           namespaces (list[str]):
           region (str):
    """

    aws_connection_id: UUID
    cluster_name: str
    id: UUID
    kind: Literal["AWS_EKS_EXPLICIT"]
    namespaces: list[str]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        cluster_name = self.cluster_name

        id = str(self.id)

        kind = self.kind

        namespaces = self.namespaces

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "cluster_name": cluster_name,
                "id": id,
                "kind": kind,
                "namespaces": namespaces,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        cluster_name = d.pop("cluster_name")

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_EKS_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_EKS_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_EKS_EXPLICIT', got '{kind}'")

        namespaces = cast(list[str], d.pop("namespaces"))

        region = d.pop("region")

        evidence_adapter_v2_type_3 = cls(
            aws_connection_id=aws_connection_id,
            cluster_name=cluster_name,
            id=id,
            kind=kind,
            namespaces=namespaces,
            region=region,
        )

        evidence_adapter_v2_type_3.additional_properties = d
        return evidence_adapter_v2_type_3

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
