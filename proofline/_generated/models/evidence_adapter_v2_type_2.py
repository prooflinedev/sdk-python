from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.ecs_target import EcsTarget


T = TypeVar("T", bound="EvidenceAdapterV2Type2")


@_attrs_define
class EvidenceAdapterV2Type2:
    """
    Attributes:
        aws_connection_id (UUID):
        id (UUID):
        kind (Literal['AWS_ECS_EXPLICIT']):
        region (str):
        targets (list[EcsTarget]):
    """

    aws_connection_id: UUID
    id: UUID
    kind: Literal["AWS_ECS_EXPLICIT"]
    region: str
    targets: list[EcsTarget]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        id = str(self.id)

        kind = self.kind

        region = self.region

        targets = []
        for targets_item_data in self.targets:
            targets_item = targets_item_data.to_dict()
            targets.append(targets_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "id": id,
                "kind": kind,
                "region": region,
                "targets": targets,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ecs_target import EcsTarget  # noqa: PLC0415

        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_ECS_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_ECS_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_ECS_EXPLICIT', got '{kind}'")

        region = d.pop("region")

        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = EcsTarget.from_dict(targets_item_data)

            targets.append(targets_item)

        evidence_adapter_v2_type_2 = cls(
            aws_connection_id=aws_connection_id,
            id=id,
            kind=kind,
            region=region,
            targets=targets,
        )

        evidence_adapter_v2_type_2.additional_properties = d
        return evidence_adapter_v2_type_2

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
