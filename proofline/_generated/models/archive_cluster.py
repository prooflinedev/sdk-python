from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ArchiveCluster")


@_attrs_define
class ArchiveCluster:
    """Closes a cluster with a final revision that names no member.

    Attributes:
        expected_revision (int):
        request_id (UUID):
    """

    expected_revision: int
    request_id: UUID

    def to_dict(self) -> dict[str, Any]:
        expected_revision = self.expected_revision

        request_id = str(self.request_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
                "request_id": request_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        request_id = UUID(d.pop("request_id"))

        archive_cluster = cls(
            expected_revision=expected_revision,
            request_id=request_id,
        )

        return archive_cluster
