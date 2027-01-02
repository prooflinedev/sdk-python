from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.setup_deployment_target_kind import SetupDeploymentTargetKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetSetupDeploymentTargetRequest")


@_attrs_define
class SetSetupDeploymentTargetRequest:
    """
    Attributes:
        kind (SetupDeploymentTargetKind): Discriminator for where a chosen repository deploys during setup.
        host_name (None | str | Unset): Customer-supplied host name when `kind` is `other_host` (1 to 120
             characters after trimming). Omit or send null for every other kind.
    """

    kind: SetupDeploymentTargetKind
    host_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        host_name: None | str | Unset
        if isinstance(self.host_name, Unset):
            host_name = UNSET
        else:
            host_name = self.host_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if host_name is not UNSET:
            field_dict["host_name"] = host_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = SetupDeploymentTargetKind(d.pop("kind"))

        def _parse_host_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        host_name = _parse_host_name(d.pop("host_name", UNSET))

        set_setup_deployment_target_request = cls(
            kind=kind,
            host_name=host_name,
        )

        return set_setup_deployment_target_request
