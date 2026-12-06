from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.repository_cluster_member import RepositoryClusterMember


T = TypeVar("T", bound="RepositoryCluster")


@_attrs_define
class RepositoryCluster:
    """A repository cluster at its current revision.

    Attributes:
        archived (bool): Whether the cluster was archived. An archived cluster has no members.
        id (UUID):
        members (list[RepositoryClusterMember]):
        name (str):
        revision (int): The current revision's number. Each change writes a new revision.
        updated_at (datetime.datetime):
    """

    archived: bool
    id: UUID
    members: list[RepositoryClusterMember]
    name: str
    revision: int
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        archived = self.archived

        id = str(self.id)

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        name = self.name

        revision = self.revision

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "archived": archived,
                "id": id,
                "members": members,
                "name": name,
                "revision": revision,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_cluster_member import RepositoryClusterMember  # noqa: PLC0415

        d = dict(src_dict)
        archived = d.pop("archived")

        id = UUID(d.pop("id"))

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = RepositoryClusterMember.from_dict(members_item_data)

            members.append(members_item)

        name = d.pop("name")

        revision = d.pop("revision")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        repository_cluster = cls(
            archived=archived,
            id=id,
            members=members,
            name=name,
            revision=revision,
            updated_at=updated_at,
        )

        repository_cluster.additional_properties = d
        return repository_cluster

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
