from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="OpenAwsInventoryRepairChange")


@_attrs_define
class OpenAwsInventoryRepairChange:
    """
    Attributes:
        path (str): The `.tf` file to create or add to, from the repository root.
        policy_name (str): The `policy_name` of the repair the administrator read. The request is
             refused when the connection's refused reads have changed since.
        repository_id (UUID): A connected repository of the same organization.
    """

    path: str
    policy_name: str
    repository_id: UUID

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        policy_name = self.policy_name

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "policy_name": policy_name,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        policy_name = d.pop("policy_name")

        repository_id = UUID(d.pop("repository_id"))

        open_aws_inventory_repair_change = cls(
            path=path,
            policy_name=policy_name,
            repository_id=repository_id,
        )

        return open_aws_inventory_repair_change
