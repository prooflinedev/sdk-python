from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AlarmIntakeView")


@_attrs_define
class AlarmIntakeView:
    """One `CloudWatch` alarm intake binding, without its key. Proofline issues the
    key with the binding, and the customer supplies it at deployment.

       Attributes:
           alarm_arns (list[str]): The exact alarm ARNs this binding accepts.
           endpoint (str): The HTTPS URL that receives this binding's alarms.
           environment_id (UUID):
           intake_id (UUID): The binding identifier the forwarding template names.
           region (str):
    """

    alarm_arns: list[str]
    endpoint: str
    environment_id: UUID
    intake_id: UUID
    region: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alarm_arns = self.alarm_arns

        endpoint = self.endpoint

        environment_id = str(self.environment_id)

        intake_id = str(self.intake_id)

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alarm_arns": alarm_arns,
                "endpoint": endpoint,
                "environment_id": environment_id,
                "intake_id": intake_id,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alarm_arns = cast(list[str], d.pop("alarm_arns"))

        endpoint = d.pop("endpoint")

        environment_id = UUID(d.pop("environment_id"))

        intake_id = UUID(d.pop("intake_id"))

        region = d.pop("region")

        alarm_intake_view = cls(
            alarm_arns=alarm_arns,
            endpoint=endpoint,
            environment_id=environment_id,
            intake_id=intake_id,
            region=region,
        )

        alarm_intake_view.additional_properties = d
        return alarm_intake_view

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
