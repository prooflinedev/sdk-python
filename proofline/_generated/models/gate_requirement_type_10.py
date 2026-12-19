from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GateRequirementType10")


@_attrs_define
class GateRequirementType10:
    """`capacity`: the PostgreSQL flexible server a Container App connects
    to, and the connections each replica opens.

       Attributes:
           kind (Literal['CONTAINER_APP_POSTGRESQL']):
           pool_size (int):
           postgresql_server (str):
    """

    kind: Literal["CONTAINER_APP_POSTGRESQL"]
    pool_size: int
    postgresql_server: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        pool_size = self.pool_size

        postgresql_server = self.postgresql_server

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "pool_size": pool_size,
                "postgresql_server": postgresql_server,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["CONTAINER_APP_POSTGRESQL"], d.pop("kind"))
        if kind != "CONTAINER_APP_POSTGRESQL":
            raise ValueError(f"kind must match const 'CONTAINER_APP_POSTGRESQL', got '{kind}'")

        pool_size = d.pop("pool_size")

        postgresql_server = d.pop("postgresql_server")

        gate_requirement_type_10 = cls(
            kind=kind,
            pool_size=pool_size,
            postgresql_server=postgresql_server,
        )

        return gate_requirement_type_10
