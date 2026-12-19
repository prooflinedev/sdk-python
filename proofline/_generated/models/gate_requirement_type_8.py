from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.gate_requirement_container_app_key_binding import (
    GateRequirementContainerAppKeyBinding,
)

T = TypeVar("T", bound="GateRequirementType8")


@_attrs_define
class GateRequirementType8:
    """`secrets`: a container of the Container App sets the key with this
    binding.

       Attributes:
           binding (GateRequirementContainerAppKeyBinding): How a key reaches a Container App's container: a `plain` value,
               or a
                `secret` of the app.
           kind (Literal['CONTAINER_APP_KEY']):
           name (str):
    """

    binding: GateRequirementContainerAppKeyBinding
    kind: Literal["CONTAINER_APP_KEY"]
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
        binding = GateRequirementContainerAppKeyBinding(d.pop("binding"))

        kind = cast(Literal["CONTAINER_APP_KEY"], d.pop("kind"))
        if kind != "CONTAINER_APP_KEY":
            raise ValueError(f"kind must match const 'CONTAINER_APP_KEY', got '{kind}'")

        name = d.pop("name")

        gate_requirement_type_8 = cls(
            binding=binding,
            kind=kind,
            name=name,
        )

        return gate_requirement_type_8
