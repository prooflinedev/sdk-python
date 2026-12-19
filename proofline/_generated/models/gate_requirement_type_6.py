from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementType6")


@_attrs_define
class GateRequirementType6:
    """`capacity`: the task count an ECS release needs, with CPU units and
    MiB of memory per task when stated.

       Attributes:
           desired_count (int):
           kind (Literal['ECS_CAPACITY']):
           cpu (int | None | Unset):
           memory (int | None | Unset):
    """

    desired_count: int
    kind: Literal["ECS_CAPACITY"]
    cpu: int | None | Unset = UNSET
    memory: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        desired_count = self.desired_count

        kind = self.kind

        cpu: int | None | Unset
        if isinstance(self.cpu, Unset):
            cpu = UNSET
        else:
            cpu = self.cpu

        memory: int | None | Unset
        if isinstance(self.memory, Unset):
            memory = UNSET
        else:
            memory = self.memory

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "desired_count": desired_count,
                "kind": kind,
            }
        )
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if memory is not UNSET:
            field_dict["memory"] = memory

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        desired_count = d.pop("desired_count")

        kind = cast(Literal["ECS_CAPACITY"], d.pop("kind"))
        if kind != "ECS_CAPACITY":
            raise ValueError(f"kind must match const 'ECS_CAPACITY', got '{kind}'")

        def _parse_cpu(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cpu = _parse_cpu(d.pop("cpu", UNSET))

        def _parse_memory(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        memory = _parse_memory(d.pop("memory", UNSET))

        gate_requirement_type_6 = cls(
            desired_count=desired_count,
            kind=kind,
            cpu=cpu,
            memory=memory,
        )

        return gate_requirement_type_6
