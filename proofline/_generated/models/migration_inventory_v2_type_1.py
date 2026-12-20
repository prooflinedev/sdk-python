from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="MigrationInventoryV2Type1")


@_attrs_define
class MigrationInventoryV2Type1:
    """
    Attributes:
        directory (str):
        kind (Literal['DIRECTORY']):
    """

    directory: str
    kind: Literal["DIRECTORY"]

    def to_dict(self) -> dict[str, Any]:
        directory = self.directory

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "directory": directory,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        directory = d.pop("directory")

        kind = cast(Literal["DIRECTORY"], d.pop("kind"))
        if kind != "DIRECTORY":
            raise ValueError(f"kind must match const 'DIRECTORY', got '{kind}'")

        migration_inventory_v2_type_1 = cls(
            directory=directory,
            kind=kind,
        )

        return migration_inventory_v2_type_1
