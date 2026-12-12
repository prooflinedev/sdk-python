from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PostgresCatalogConnectionDemand")


@_attrs_define
class PostgresCatalogConnectionDemand:
    """Peak ordinary-client connections on the database server, across all pools
    and any rollout overlap.

       Attributes:
           after (int): After a change.
           before (int): Before a change.
    """

    after: int
    before: int

    def to_dict(self) -> dict[str, Any]:
        after = self.after

        before = self.before

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "after": after,
                "before": before,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        after = d.pop("after")

        before = d.pop("before")

        postgres_catalog_connection_demand = cls(
            after=after,
            before=before,
        )

        return postgres_catalog_connection_demand
