from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetupDeploymentTargetType0")


@_attrs_define
class SetupDeploymentTargetType0:
    """The repository deploys to a supported cloud (AWS, Google Cloud or Azure).

    Attributes:
        kind (Literal['supported_cloud']):
    """

    kind: Literal["supported_cloud"]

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
        kind = cast(Literal["supported_cloud"], d.pop("kind"))
        if kind != "supported_cloud":
            raise ValueError(f"kind must match const 'supported_cloud', got '{kind}'")

        setup_deployment_target_type_0 = cls(
            kind=kind,
        )

        return setup_deployment_target_type_0
