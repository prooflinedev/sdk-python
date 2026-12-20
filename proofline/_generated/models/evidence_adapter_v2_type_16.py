from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type16")


@_attrs_define
class EvidenceAdapterV2Type16:
    """
    Attributes:
        aws_connection_id (UUID):
        id (UUID):
        kind (Literal['AWS_COGNITO_EXPLICIT']):
        region (str):
        user_pools (list[str]): An explicit allowlist of Cognito user pool ids. It bounds a read to
             each named pool's own configuration: never a list-all-pools read
             presented as the whole account, and never a user record, group or
             admin action.
    """

    aws_connection_id: UUID
    id: UUID
    kind: Literal["AWS_COGNITO_EXPLICIT"]
    region: str
    user_pools: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        id = str(self.id)

        kind = self.kind

        region = self.region

        user_pools = self.user_pools

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "id": id,
                "kind": kind,
                "region": region,
                "user_pools": user_pools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_COGNITO_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_COGNITO_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_COGNITO_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        user_pools = cast(list[str], d.pop("user_pools"))

        evidence_adapter_v2_type_16 = cls(
            aws_connection_id=aws_connection_id,
            id=id,
            kind=kind,
            region=region,
            user_pools=user_pools,
        )

        evidence_adapter_v2_type_16.additional_properties = d
        return evidence_adapter_v2_type_16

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
