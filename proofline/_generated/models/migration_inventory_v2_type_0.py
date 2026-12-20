from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="MigrationInventoryV2Type0")


@_attrs_define
class MigrationInventoryV2Type0:
    """
    Attributes:
        kind (Literal['DISABLED']):
    """

    kind: Literal["DISABLED"]

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["DISABLED"], d.pop("kind"))
        if kind != "DISABLED":
            raise ValueError(f"kind must match const 'DISABLED', got '{kind}'")

        migration_inventory_v2_type_0 = cls(
            kind=kind,
        )

        return migration_inventory_v2_type_0
