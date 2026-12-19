from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GateRequirementType3")


@_attrs_define
class GateRequirementType3:
    """`capacity`: the Cloud SQL instance the service connects to, by
    connection name, and the connections each instance opens.

       Attributes:
           instance (str):
           kind (Literal['CLOUD_SQL_CONNECTION']):
           pool_size (int):
    """

    instance: str
    kind: Literal["CLOUD_SQL_CONNECTION"]
    pool_size: int

    def to_dict(self) -> dict[str, Any]:
        instance = self.instance

        kind = self.kind

        pool_size = self.pool_size

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "instance": instance,
                "kind": kind,
                "pool_size": pool_size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instance = d.pop("instance")

        kind = cast(Literal["CLOUD_SQL_CONNECTION"], d.pop("kind"))
        if kind != "CLOUD_SQL_CONNECTION":
            raise ValueError(f"kind must match const 'CLOUD_SQL_CONNECTION', got '{kind}'")

        pool_size = d.pop("pool_size")

        gate_requirement_type_3 = cls(
            instance=instance,
            kind=kind,
            pool_size=pool_size,
        )

        return gate_requirement_type_3
