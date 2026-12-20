from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ec_2_instance_selector import Ec2InstanceSelector


T = TypeVar("T", bound="EvidenceAdapterV2Type8")


@_attrs_define
class EvidenceAdapterV2Type8:
    """
    Attributes:
        aws_connection_id (UUID):
        id (UUID):
        instances (list[Ec2InstanceSelector]):
        kind (Literal['AWS_EC2_EXPLICIT']):
        region (str):
    """

    aws_connection_id: UUID
    id: UUID
    instances: list[Ec2InstanceSelector]
    kind: Literal["AWS_EC2_EXPLICIT"]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        id = str(self.id)

        instances = []
        for instances_item_data in self.instances:
            instances_item = instances_item_data.to_dict()
            instances.append(instances_item)

        kind = self.kind

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "id": id,
                "instances": instances,
                "kind": kind,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ec_2_instance_selector import Ec2InstanceSelector  # noqa: PLC0415

        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        id = UUID(d.pop("id"))

        instances = []
        _instances = d.pop("instances")
        for instances_item_data in _instances:
            instances_item = Ec2InstanceSelector.from_dict(instances_item_data)

            instances.append(instances_item)

        kind = cast(Literal["AWS_EC2_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_EC2_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_EC2_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        evidence_adapter_v2_type_8 = cls(
            aws_connection_id=aws_connection_id,
            id=id,
            instances=instances,
            kind=kind,
            region=region,
        )

        evidence_adapter_v2_type_8.additional_properties = d
        return evidence_adapter_v2_type_8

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
