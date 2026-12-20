from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CloudMonitoringIntakeIssued")


@_attrs_define
class CloudMonitoringIntakeIssued:
    """An issued intake. `credential` is shown once and stored nowhere.

    Attributes:
        credential (str): The basic-auth password of the webhook channel. Shown once.
        environment_id (UUID):
        gcp_connection_id (UUID):
        id (UUID):
        user (str): The basic-auth user name of the webhook channel.
        webhook_path (str): The webhook path, relative to the deployment's public origin.
    """

    credential: str
    environment_id: UUID
    gcp_connection_id: UUID
    id: UUID
    user: str
    webhook_path: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credential = self.credential

        environment_id = str(self.environment_id)

        gcp_connection_id = str(self.gcp_connection_id)

        id = str(self.id)

        user = self.user

        webhook_path = self.webhook_path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credential": credential,
                "environment_id": environment_id,
                "gcp_connection_id": gcp_connection_id,
                "id": id,
                "user": user,
                "webhook_path": webhook_path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credential = d.pop("credential")

        environment_id = UUID(d.pop("environment_id"))

        gcp_connection_id = UUID(d.pop("gcp_connection_id"))

        id = UUID(d.pop("id"))

        user = d.pop("user")

        webhook_path = d.pop("webhook_path")

        cloud_monitoring_intake_issued = cls(
            credential=credential,
            environment_id=environment_id,
            gcp_connection_id=gcp_connection_id,
            id=id,
            user=user,
            webhook_path=webhook_path,
        )

        cloud_monitoring_intake_issued.additional_properties = d
        return cloud_monitoring_intake_issued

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
