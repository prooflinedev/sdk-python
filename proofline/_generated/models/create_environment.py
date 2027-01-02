from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.aws_scope import AwsScope
    from ..models.repository_scope import RepositoryScope


T = TypeVar("T", bound="CreateEnvironment")


@_attrs_define
class CreateEnvironment:
    """
    Attributes:
        display_name (str):
        external_key (str):
        request_id (UUID): Reuse this UUID only for retries of the same creation.
        aws_connections (list[AwsScope] | Unset):
        repositories (list[RepositoryScope] | Unset):
    """

    display_name: str
    external_key: str
    request_id: UUID
    aws_connections: list[AwsScope] | Unset = UNSET
    repositories: list[RepositoryScope] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        external_key = self.external_key

        request_id = str(self.request_id)

        aws_connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.aws_connections, Unset):
            aws_connections = []
            for aws_connections_item_data in self.aws_connections:
                aws_connections_item = aws_connections_item_data.to_dict()
                aws_connections.append(aws_connections_item)

        repositories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.repositories, Unset):
            repositories = []
            for repositories_item_data in self.repositories:
                repositories_item = repositories_item_data.to_dict()
                repositories.append(repositories_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_name": display_name,
                "external_key": external_key,
                "request_id": request_id,
            }
        )
        if aws_connections is not UNSET:
            field_dict["aws_connections"] = aws_connections
        if repositories is not UNSET:
            field_dict["repositories"] = repositories

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.aws_scope import AwsScope  # noqa: PLC0415
        from ..models.repository_scope import RepositoryScope  # noqa: PLC0415

        d = dict(src_dict)
        display_name = d.pop("display_name")

        external_key = d.pop("external_key")

        request_id = UUID(d.pop("request_id"))

        _aws_connections = d.pop("aws_connections", UNSET)
        aws_connections: list[AwsScope] | Unset = UNSET
        if _aws_connections is not UNSET:
            aws_connections = []
            for aws_connections_item_data in _aws_connections:
                aws_connections_item = AwsScope.from_dict(aws_connections_item_data)

                aws_connections.append(aws_connections_item)

        _repositories = d.pop("repositories", UNSET)
        repositories: list[RepositoryScope] | Unset = UNSET
        if _repositories is not UNSET:
            repositories = []
            for repositories_item_data in _repositories:
                repositories_item = RepositoryScope.from_dict(repositories_item_data)

                repositories.append(repositories_item)

        create_environment = cls(
            display_name=display_name,
            external_key=external_key,
            request_id=request_id,
            aws_connections=aws_connections,
            repositories=repositories,
        )

        return create_environment
