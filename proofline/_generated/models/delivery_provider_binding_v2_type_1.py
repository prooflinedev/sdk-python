from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeliveryProviderBindingV2Type1")


@_attrs_define
class DeliveryProviderBindingV2Type1:
    """The one AWS `CodePipeline` pipeline that delivers this target, read
    through `aws_connection_id`. `source_action_name` names the pipeline's
    source action whose revision is the target repository's commit; a
    pipeline with several sources has no other way to say which one.

       Attributes:
           aws_connection_id (UUID):
           delivery_target_id (UUID):
           pipeline_name (str):
           provider (Literal['AWS_CODEPIPELINE']):
           region (str):
           source_action_name (str):
    """

    aws_connection_id: UUID
    delivery_target_id: UUID
    pipeline_name: str
    provider: Literal["AWS_CODEPIPELINE"]
    region: str
    source_action_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        aws_connection_id = str(self.aws_connection_id)

        delivery_target_id = str(self.delivery_target_id)

        pipeline_name = self.pipeline_name

        provider = self.provider

        region = self.region

        source_action_name = self.source_action_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "aws_connection_id": aws_connection_id,
                "delivery_target_id": delivery_target_id,
                "pipeline_name": pipeline_name,
                "provider": provider,
                "region": region,
                "source_action_name": source_action_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        aws_connection_id = UUID(d.pop("aws_connection_id"))

        delivery_target_id = UUID(d.pop("delivery_target_id"))

        pipeline_name = d.pop("pipeline_name")

        provider = cast(Literal["AWS_CODEPIPELINE"], d.pop("provider"))
        if provider != "AWS_CODEPIPELINE":
            raise ValueError(f"provider must match const 'AWS_CODEPIPELINE', got '{provider}'")

        region = d.pop("region")

        source_action_name = d.pop("source_action_name")

        delivery_provider_binding_v2_type_1 = cls(
            aws_connection_id=aws_connection_id,
            delivery_target_id=delivery_target_id,
            pipeline_name=pipeline_name,
            provider=provider,
            region=region,
            source_action_name=source_action_name,
        )

        delivery_provider_binding_v2_type_1.additional_properties = d
        return delivery_provider_binding_v2_type_1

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
