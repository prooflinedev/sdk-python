from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type6")


@_attrs_define
class EvidenceAdapterV2Type6:
    """
    Attributes:
        aws_connection_id (UUID):
        bucket (str):
        environment (str):
        id (UUID):
        key (str):
        kind (Literal['AWS_TERRAFORM_STATE_S3_EXPLICIT']):
        region (str):
    """

    aws_connection_id: UUID
    bucket: str
    environment: str
    id: UUID
    key: str
    kind: Literal["AWS_TERRAFORM_STATE_S3_EXPLICIT"]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        bucket = self.bucket

        environment = self.environment

        id = str(self.id)

        key = self.key

        kind = self.kind

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "bucket": bucket,
                "environment": environment,
                "id": id,
                "key": key,
                "kind": kind,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        bucket = d.pop("bucket")

        environment = d.pop("environment")

        id = UUID(d.pop("id"))

        key = d.pop("key")

        kind = cast(Literal["AWS_TERRAFORM_STATE_S3_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_TERRAFORM_STATE_S3_EXPLICIT":
            raise ValueError(
                f"kind must match const 'AWS_TERRAFORM_STATE_S3_EXPLICIT', got '{kind}'"
            )

        region = d.pop("region")

        evidence_adapter_v2_type_6 = cls(
            aws_connection_id=aws_connection_id,
            bucket=bucket,
            environment=environment,
            id=id,
            key=key,
            kind=kind,
            region=region,
        )

        evidence_adapter_v2_type_6.additional_properties = d
        return evidence_adapter_v2_type_6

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
