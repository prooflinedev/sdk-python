from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="DeliveryProviderBindingV2Type2")


@_attrs_define
class DeliveryProviderBindingV2Type2:
    """The one AWS Amplify Hosting branch that delivers this target, read
    through `aws_connection_id`.

       Attributes:
           app_id (str):
           aws_connection_id (UUID):
           branch_name (str):
           delivery_target_id (UUID):
           provider (Literal['AWS_AMPLIFY']):
           region (str):
    """

    app_id: str
    aws_connection_id: UUID
    branch_name: str
    delivery_target_id: UUID
    provider: Literal["AWS_AMPLIFY"]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        aws_connection_id = str(self.aws_connection_id)

        branch_name = self.branch_name

        delivery_target_id = str(self.delivery_target_id)

        provider = self.provider

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_id": app_id,
                "aws_connection_id": aws_connection_id,
                "branch_name": branch_name,
                "delivery_target_id": delivery_target_id,
                "provider": provider,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("app_id")

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        branch_name = d.pop("branch_name")

        delivery_target_id = UUID(d.pop("delivery_target_id"))

        provider = cast(Literal["AWS_AMPLIFY"], d.pop("provider"))
        if provider != "AWS_AMPLIFY":
            raise ValueError(f"provider must match const 'AWS_AMPLIFY', got '{provider}'")

        region = d.pop("region")

        delivery_provider_binding_v2_type_2 = cls(
            app_id=app_id,
            aws_connection_id=aws_connection_id,
            branch_name=branch_name,
            delivery_target_id=delivery_target_id,
            provider=provider,
            region=region,
        )

        delivery_provider_binding_v2_type_2.additional_properties = d
        return delivery_provider_binding_v2_type_2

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
