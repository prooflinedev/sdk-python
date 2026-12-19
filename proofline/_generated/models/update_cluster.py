from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.member import Member


T = TypeVar("T", bound="UpdateCluster")


@_attrs_define
class UpdateCluster:
    """A cluster's complete next name and member set, made against
    `expected_revision`.

       Attributes:
           expected_revision (int):
           members (list[Member]):
           name (str):
           request_id (UUID):
    """

    expected_revision: int
    members: list[Member]
    name: str
    request_id: UUID

    def to_dict(self) -> dict[str, Any]:
        expected_revision = self.expected_revision

        members = []
        for members_item_data in self.members:
            members_item = members_item_data.to_dict()
            members.append(members_item)

        name = self.name

        request_id = str(self.request_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
                "members": members,
                "name": name,
                "request_id": request_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.member import Member  # noqa: PLC0415

        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = Member.from_dict(members_item_data)

            members.append(members_item)

        name = d.pop("name")

        request_id = UUID(d.pop("request_id"))

        update_cluster = cls(
            expected_revision=expected_revision,
            members=members,
            name=name,
            request_id=request_id,
        )

        return update_cluster
