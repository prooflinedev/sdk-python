from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Never, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evidence_kind import EvidenceKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateGcpConnection")


def _missing_project() -> Never:
    raise TypeError("GCP requires environment_id, project_id and project_number")


@_attrs_define
class CreateGcpConnection:
    """Omit both cluster coordinates for project inventory. Supply both to connect a GKE cluster.

    Attributes:
        environment_id (UUID):
        project_id (str):
        project_number (str):
        cluster_location (str | Unset):
        cluster_name (str | Unset):
        service_account (None | str | Unset): Only GKE accepts an existing account.
        connection_kind (EvidenceKind | None | Unset): GCP_INVENTORY by default, or GCP_GKE for a cluster.
    """

    cluster_location: str | Unset = UNSET
    cluster_name: str | Unset = UNSET
    environment_id: UUID = _attrs_field(factory=_missing_project)
    project_id: str = _attrs_field(factory=_missing_project)
    project_number: str = _attrs_field(factory=_missing_project)
    service_account: None | str | Unset = UNSET
    connection_kind: EvidenceKind | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        environment_id = str(self.environment_id)

        project_id = self.project_id

        project_number = self.project_number

        cluster_location = self.cluster_location

        cluster_name = self.cluster_name

        service_account: None | str | Unset
        if isinstance(self.service_account, Unset):
            service_account = UNSET
        else:
            service_account = self.service_account

        connection_kind: None | str | Unset
        if isinstance(self.connection_kind, Unset):
            connection_kind = UNSET
        elif isinstance(self.connection_kind, EvidenceKind):
            connection_kind = self.connection_kind.value
        else:
            connection_kind = self.connection_kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
                "project_id": project_id,
                "project_number": project_number,
            }
        )
        if cluster_location is not UNSET:
            field_dict["cluster_location"] = cluster_location
        if cluster_name is not UNSET:
            field_dict["cluster_name"] = cluster_name
        if service_account is not UNSET:
            field_dict["service_account"] = service_account
        if connection_kind is not UNSET:
            field_dict["connection_kind"] = connection_kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment_id = UUID(d.pop("environment_id"))

        project_id = d.pop("project_id")

        project_number = d.pop("project_number")

        cluster_location = d.pop("cluster_location", UNSET)

        cluster_name = d.pop("cluster_name", UNSET)

        def _parse_service_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_account = _parse_service_account(d.pop("service_account", UNSET))

        def _parse_connection_kind(data: object) -> EvidenceKind | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                connection_kind_type_0 = EvidenceKind(data)

                return connection_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceKind | None | Unset, data)

        connection_kind = _parse_connection_kind(d.pop("connection_kind", UNSET))

        create_gcp_connection = cls(
            environment_id=environment_id,
            project_id=project_id,
            project_number=project_number,
            cluster_location=cluster_location,
            cluster_name=cluster_name,
            service_account=service_account,
            connection_kind=connection_kind,
        )

        return create_gcp_connection
