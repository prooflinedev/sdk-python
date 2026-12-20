from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateGcpConnection")


@_attrs_define
class CreateGcpConnection:
    """
    Attributes:
        cluster_location (str):
        cluster_name (str):
        environment_id (UUID):
        project_id (str):
        project_number (str):
        service_account (None | str | Unset): Omit to provision a dedicated account through the setup installer.
    """

    cluster_location: str
    cluster_name: str
    environment_id: UUID
    project_id: str
    project_number: str
    service_account: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cluster_location = self.cluster_location

        cluster_name = self.cluster_name

        environment_id = str(self.environment_id)

        project_id = self.project_id

        project_number = self.project_number

        service_account: None | str | Unset
        if isinstance(self.service_account, Unset):
            service_account = UNSET
        else:
            service_account = self.service_account

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "cluster_location": cluster_location,
                "cluster_name": cluster_name,
                "environment_id": environment_id,
                "project_id": project_id,
                "project_number": project_number,
            }
        )
        if service_account is not UNSET:
            field_dict["service_account"] = service_account

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cluster_location = d.pop("cluster_location")

        cluster_name = d.pop("cluster_name")

        environment_id = UUID(d.pop("environment_id"))

        project_id = d.pop("project_id")

        project_number = d.pop("project_number")

        def _parse_service_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_account = _parse_service_account(d.pop("service_account", UNSET))

        create_gcp_connection = cls(
            cluster_location=cluster_location,
            cluster_name=cluster_name,
            environment_id=environment_id,
            project_id=project_id,
            project_number=project_number,
            service_account=service_account,
        )

        return create_gcp_connection
