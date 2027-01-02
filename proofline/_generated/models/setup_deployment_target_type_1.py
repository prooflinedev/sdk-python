from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetupDeploymentTargetType1")


@_attrs_define
class SetupDeploymentTargetType1:
    """The repository deploys to a named host Proofline cannot read
    infrastructure from (for example, Vercel, Fly.io or on-premises).

       Attributes:
           host_name (str): Customer-supplied host name (1 to 120 characters after trimming).
                Untrusted display text.
           kind (Literal['other_host']):
    """

    host_name: str
    kind: Literal["other_host"]

    def to_dict(self) -> dict[str, Any]:
        host_name = self.host_name

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "host_name": host_name,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        host_name = d.pop("host_name")

        kind = cast(Literal["other_host"], d.pop("kind"))
        if kind != "other_host":
            raise ValueError(f"kind must match const 'other_host', got '{kind}'")

        setup_deployment_target_type_1 = cls(
            host_name=host_name,
            kind=kind,
        )

        return setup_deployment_target_type_1
