from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type12")


@_attrs_define
class EvidenceAdapterV2Type12:
    """One IAM Access Analyzer. It bounds a read to that analyzer's active
    findings, never an analyzer listing.

       Attributes:
           analyzer_arn (str):
           aws_connection_id (UUID):
           id (UUID):
           kind (Literal['AWS_ACCESS_ANALYZER_EXPLICIT']):
           region (str):
    """

    analyzer_arn: str
    aws_connection_id: UUID
    id: UUID
    kind: Literal["AWS_ACCESS_ANALYZER_EXPLICIT"]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        analyzer_arn = self.analyzer_arn

        aws_connection_id = str(self.aws_connection_id)

        id = str(self.id)

        kind = self.kind

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "analyzer_arn": analyzer_arn,
                "aws_connection_id": aws_connection_id,
                "id": id,
                "kind": kind,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        analyzer_arn = d.pop("analyzer_arn")

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_ACCESS_ANALYZER_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_ACCESS_ANALYZER_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_ACCESS_ANALYZER_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        evidence_adapter_v2_type_12 = cls(
            analyzer_arn=analyzer_arn,
            aws_connection_id=aws_connection_id,
            id=id,
            kind=kind,
            region=region,
        )

        evidence_adapter_v2_type_12.additional_properties = d
        return evidence_adapter_v2_type_12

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
