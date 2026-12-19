from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..models.listener_protocol import ListenerProtocol
from ..models.load_balancer_scheme import LoadBalancerScheme
from ..models.load_balancer_type import LoadBalancerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementType5")


@_attrs_define
class GateRequirementType5:
    """`network`: a listener that must front the ECS service through a target group.

    Attributes:
        kind (Literal['ECS_LISTENER']):
        load_balancer (str):
        port (int):
        protocol (ListenerProtocol): Expected ELBv2 listener protocol.
        load_balancer_type (LoadBalancerType | None | Unset):
        scheme (LoadBalancerScheme | None | Unset):
    """

    kind: Literal["ECS_LISTENER"]
    load_balancer: str
    port: int
    protocol: ListenerProtocol
    load_balancer_type: LoadBalancerType | None | Unset = UNSET
    scheme: LoadBalancerScheme | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        load_balancer = self.load_balancer

        port = self.port

        protocol = self.protocol.value

        load_balancer_type: None | str | Unset
        if isinstance(self.load_balancer_type, Unset):
            load_balancer_type = UNSET
        elif isinstance(self.load_balancer_type, LoadBalancerType):
            load_balancer_type = self.load_balancer_type.value
        else:
            load_balancer_type = self.load_balancer_type

        scheme: None | str | Unset
        if isinstance(self.scheme, Unset):
            scheme = UNSET
        elif isinstance(self.scheme, LoadBalancerScheme):
            scheme = self.scheme.value
        else:
            scheme = self.scheme

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "load_balancer": load_balancer,
                "port": port,
                "protocol": protocol,
            }
        )
        if load_balancer_type is not UNSET:
            field_dict["load_balancer_type"] = load_balancer_type
        if scheme is not UNSET:
            field_dict["scheme"] = scheme

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["ECS_LISTENER"], d.pop("kind"))
        if kind != "ECS_LISTENER":
            raise ValueError(f"kind must match const 'ECS_LISTENER', got '{kind}'")

        load_balancer = d.pop("load_balancer")

        port = d.pop("port")

        protocol = ListenerProtocol(d.pop("protocol"))

        def _parse_load_balancer_type(data: object) -> LoadBalancerType | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                load_balancer_type_type_0 = LoadBalancerType(data)

                return load_balancer_type_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LoadBalancerType | None | Unset, data)

        load_balancer_type = _parse_load_balancer_type(d.pop("load_balancer_type", UNSET))

        def _parse_scheme(data: object) -> LoadBalancerScheme | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheme_type_0 = LoadBalancerScheme(data)

                return scheme_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LoadBalancerScheme | None | Unset, data)

        scheme = _parse_scheme(d.pop("scheme", UNSET))

        gate_requirement_type_5 = cls(
            kind=kind,
            load_balancer=load_balancer,
            port=port,
            protocol=protocol,
            load_balancer_type=load_balancer_type,
            scheme=scheme,
        )

        return gate_requirement_type_5
