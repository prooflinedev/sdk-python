from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetupDeploymentTargetType2")


@_attrs_define
class SetupDeploymentTargetType2:
    """The repository does not deploy (for example, a library or documentation).

    Attributes:
        kind (Literal['nothing_deployed']):
    """

    kind: Literal["nothing_deployed"]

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
        kind = cast(Literal["nothing_deployed"], d.pop("kind"))
        if kind != "nothing_deployed":
            raise ValueError(f"kind must match const 'nothing_deployed', got '{kind}'")

        setup_deployment_target_type_2 = cls(
            kind=kind,
        )

        return setup_deployment_target_type_2
