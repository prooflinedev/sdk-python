from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EvidenceAdapterV2Type13")


@_attrs_define
class EvidenceAdapterV2Type13:
    """
    Attributes:
        application (str):
        aws_connection_id (UUID):
        deployment_group (str):
        environment_key (str): The environment this deployment group routes traffic in. Required: a
             routing event whose environment is unknown could be read as
             evidence about another environment's fleet.
        id (UUID):
        kind (Literal['AWS_CODEDEPLOY_EXPLICIT']):
        production_listener_arns (list[str]): The exact production `ELBv2` listeners this deployment group is
             claimed to control, 1 to 8. A deployment
             whose recorded route is not one of them is outside the declared
             population.
        region (str):
    """

    application: str
    aws_connection_id: UUID
    deployment_group: str
    environment_key: str
    id: UUID
    kind: Literal["AWS_CODEDEPLOY_EXPLICIT"]
    production_listener_arns: list[str]
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        application = self.application

        aws_connection_id = str(self.aws_connection_id)

        deployment_group = self.deployment_group

        environment_key = self.environment_key

        id = str(self.id)

        kind = self.kind

        production_listener_arns = self.production_listener_arns

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "application": application,
                "aws_connection_id": aws_connection_id,
                "deployment_group": deployment_group,
                "environment_key": environment_key,
                "id": id,
                "kind": kind,
                "production_listener_arns": production_listener_arns,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        application = d.pop("application")

        aws_connection_id = UUID(d.pop("aws_connection_id"))

        deployment_group = d.pop("deployment_group")

        environment_key = d.pop("environment_key")

        id = UUID(d.pop("id"))

        kind = cast(Literal["AWS_CODEDEPLOY_EXPLICIT"], d.pop("kind"))
        if kind != "AWS_CODEDEPLOY_EXPLICIT":
            raise ValueError(f"kind must match const 'AWS_CODEDEPLOY_EXPLICIT', got '{kind}'")

        production_listener_arns = cast(list[str], d.pop("production_listener_arns"))

        region = d.pop("region")

        evidence_adapter_v2_type_13 = cls(
            application=application,
            aws_connection_id=aws_connection_id,
            deployment_group=deployment_group,
            environment_key=environment_key,
            id=id,
            kind=kind,
            production_listener_arns=production_listener_arns,
            region=region,
        )

        evidence_adapter_v2_type_13.additional_properties = d
        return evidence_adapter_v2_type_13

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
