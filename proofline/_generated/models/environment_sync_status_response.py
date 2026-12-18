from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.aws_scope_view import AwsScopeView
    from ..models.bound_repository import BoundRepository
    from ..models.kian_inventory_sync_status import KianInventorySyncStatus
    from ..models.linked_cloud_connection import LinkedCloudConnection


T = TypeVar("T", bound="EnvironmentSyncStatusResponse")


@_attrs_define
class EnvironmentSyncStatusResponse:
    """
    Attributes:
        cloud_connections (list[LinkedCloudConnection]):
        display_name (str):
        environment_id (UUID):
        external_key (str):
        repositories (list[BoundRepository]):
        sync_status (KianInventorySyncStatus):
        aws_connections (list[AwsScopeView] | Unset): Regions and resource selections for this environment's linked AWS
            connections.
    """

    cloud_connections: list[LinkedCloudConnection]
    display_name: str
    environment_id: UUID
    external_key: str
    repositories: list[BoundRepository]
    sync_status: KianInventorySyncStatus
    aws_connections: list[AwsScopeView] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cloud_connections = []
        for cloud_connections_item_data in self.cloud_connections:
            cloud_connections_item = cloud_connections_item_data.to_dict()
            cloud_connections.append(cloud_connections_item)

        display_name = self.display_name

        environment_id = str(self.environment_id)

        external_key = self.external_key

        repositories = []
        for repositories_item_data in self.repositories:
            repositories_item = repositories_item_data.to_dict()
            repositories.append(repositories_item)

        sync_status = self.sync_status.to_dict()

        aws_connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.aws_connections, Unset):
            aws_connections = []
            for aws_connections_item_data in self.aws_connections:
                aws_connections_item = aws_connections_item_data.to_dict()
                aws_connections.append(aws_connections_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cloud_connections": cloud_connections,
                "display_name": display_name,
                "environment_id": environment_id,
                "external_key": external_key,
                "repositories": repositories,
                "sync_status": sync_status,
            }
        )
        if aws_connections is not UNSET:
            field_dict["aws_connections"] = aws_connections

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aws_scope_view import AwsScopeView  # noqa: PLC0415
        from ..models.bound_repository import BoundRepository  # noqa: PLC0415
        from ..models.kian_inventory_sync_status import KianInventorySyncStatus  # noqa: PLC0415
        from ..models.linked_cloud_connection import LinkedCloudConnection  # noqa: PLC0415

        d = dict(src_dict)
        cloud_connections = []
        _cloud_connections = d.pop("cloud_connections")
        for cloud_connections_item_data in _cloud_connections:
            cloud_connections_item = LinkedCloudConnection.from_dict(cloud_connections_item_data)

            cloud_connections.append(cloud_connections_item)

        display_name = d.pop("display_name")

        environment_id = UUID(d.pop("environment_id"))

        external_key = d.pop("external_key")

        repositories = []
        _repositories = d.pop("repositories")
        for repositories_item_data in _repositories:
            repositories_item = BoundRepository.from_dict(repositories_item_data)

            repositories.append(repositories_item)

        sync_status = KianInventorySyncStatus.from_dict(d.pop("sync_status"))

        _aws_connections = d.pop("aws_connections", UNSET)
        aws_connections: list[AwsScopeView] | Unset = UNSET
        if _aws_connections is not UNSET:
            aws_connections = []
            for aws_connections_item_data in _aws_connections:
                aws_connections_item = AwsScopeView.from_dict(aws_connections_item_data)

                aws_connections.append(aws_connections_item)

        environment_sync_status_response = cls(
            cloud_connections=cloud_connections,
            display_name=display_name,
            environment_id=environment_id,
            external_key=external_key,
            repositories=repositories,
            sync_status=sync_status,
            aws_connections=aws_connections,
        )

        environment_sync_status_response.additional_properties = d
        return environment_sync_status_response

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
