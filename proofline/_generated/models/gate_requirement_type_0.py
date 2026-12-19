from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.gate_requirement_key_binding import GateRequirementKeyBinding

T = TypeVar("T", bound="GateRequirementType0")


@_attrs_define
class GateRequirementType0:
    """`secrets`: the key is set on the serving revision with this binding.

    Attributes:
        binding (GateRequirementKeyBinding): How a key reaches the container: `environment` or `secret-manager` on
             Cloud Run; `plain`, `secrets-manager` or `ssm-parameter` on ECS.
        kind (Literal['REQUIRED_KEY']):
        name (str):
    """

    binding: GateRequirementKeyBinding
    kind: Literal["REQUIRED_KEY"]
    name: str

    def to_dict(self) -> dict[str, Any]:
        binding = self.binding.value

        kind = self.kind

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "binding": binding,
                "kind": kind,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        binding = GateRequirementKeyBinding(d.pop("binding"))

        kind = cast(Literal["REQUIRED_KEY"], d.pop("kind"))
        if kind != "REQUIRED_KEY":
            raise ValueError(f"kind must match const 'REQUIRED_KEY', got '{kind}'")

        name = d.pop("name")

        gate_requirement_type_0 = cls(
            binding=binding,
            kind=kind,
            name=name,
        )

        return gate_requirement_type_0
