from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementType9")


@_attrs_define
class GateRequirementType9:
    """`network`: a Container App's ingress exposure, with its target port
    and whether it allows plain HTTP when stated.

       Attributes:
           external (bool):
           kind (Literal['CONTAINER_APP_INGRESS']):
           allow_insecure (bool | None | Unset):
           target_port (int | None | Unset):
    """

    external: bool
    kind: Literal["CONTAINER_APP_INGRESS"]
    allow_insecure: bool | None | Unset = UNSET
    target_port: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        external = self.external

        kind = self.kind

        allow_insecure: bool | None | Unset
        if isinstance(self.allow_insecure, Unset):
            allow_insecure = UNSET
        else:
            allow_insecure = self.allow_insecure

        target_port: int | None | Unset
        if isinstance(self.target_port, Unset):
            target_port = UNSET
        else:
            target_port = self.target_port

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "external": external,
                "kind": kind,
            }
        )
        if allow_insecure is not UNSET:
            field_dict["allow_insecure"] = allow_insecure
        if target_port is not UNSET:
            field_dict["target_port"] = target_port

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        external = d.pop("external")

        kind = cast(Literal["CONTAINER_APP_INGRESS"], d.pop("kind"))
        if kind != "CONTAINER_APP_INGRESS":
            raise ValueError(f"kind must match const 'CONTAINER_APP_INGRESS', got '{kind}'")

        def _parse_allow_insecure(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_insecure = _parse_allow_insecure(d.pop("allow_insecure", UNSET))

        def _parse_target_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        target_port = _parse_target_port(d.pop("target_port", UNSET))

        gate_requirement_type_9 = cls(
            external=external,
            kind=kind,
            allow_insecure=allow_insecure,
            target_port=target_port,
        )

        return gate_requirement_type_9
