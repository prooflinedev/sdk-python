from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetupDeploymentTargetType3")


@_attrs_define
class SetupDeploymentTargetType3:
    """The administrator deferred cloud setup for this repository until later.

    Attributes:
        kind (Literal['later']):
    """

    kind: Literal["later"]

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
        kind = cast(Literal["later"], d.pop("kind"))
        if kind != "later":
            raise ValueError(f"kind must match const 'later', got '{kind}'")

        setup_deployment_target_type_3 = cls(
            kind=kind,
        )

        return setup_deployment_target_type_3
