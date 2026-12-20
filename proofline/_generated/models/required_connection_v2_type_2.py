from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.connection_protocol_v2 import ConnectionProtocolV2
from ..types import UNSET, Unset

T = TypeVar("T", bound="RequiredConnectionV2Type2")


@_attrs_define
class RequiredConnectionV2Type2:
    """Reviews ask whether the provider's recorded path analysis reports this
    connection open.

       Attributes:
           destination_endpoint (str): The provider id of the endpoint the service connects to: an
                `eni-`, `i-` or `vpce-` id, never a host name or an address.
           port (int):
           protocol (ConnectionProtocolV2):
           service_arn (str): The ECS service's ARN, exactly as AWS reports it.
           state (Literal['DECLARED']):
           reachability_adapter_id (None | Unset | UUID): The network reachability adapter of the same revision whose
                recorded analyses observe the connection. Without one the question
                is still asked and reported unanswered.
    """

    destination_endpoint: str
    port: int
    protocol: ConnectionProtocolV2
    service_arn: str
    state: Literal["DECLARED"]
    reachability_adapter_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        destination_endpoint = self.destination_endpoint

        port = self.port

        protocol = self.protocol.value

        service_arn = self.service_arn

        state = self.state

        reachability_adapter_id: None | str | Unset
        if isinstance(self.reachability_adapter_id, Unset):
            reachability_adapter_id = UNSET
        elif isinstance(self.reachability_adapter_id, UUID):
            reachability_adapter_id = str(self.reachability_adapter_id)
        else:
            reachability_adapter_id = self.reachability_adapter_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "destination_endpoint": destination_endpoint,
                "port": port,
                "protocol": protocol,
                "service_arn": service_arn,
                "state": state,
            }
        )
        if reachability_adapter_id is not UNSET:
            field_dict["reachability_adapter_id"] = reachability_adapter_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        destination_endpoint = d.pop("destination_endpoint")

        port = d.pop("port")

        protocol = ConnectionProtocolV2(d.pop("protocol"))

        service_arn = d.pop("service_arn")

        state = cast(Literal["DECLARED"], d.pop("state"))
        if state != "DECLARED":
            raise ValueError(f"state must match const 'DECLARED', got '{state}'")

        def _parse_reachability_adapter_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reachability_adapter_id_type_0 = UUID(data)

                return reachability_adapter_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reachability_adapter_id = _parse_reachability_adapter_id(
            d.pop("reachability_adapter_id", UNSET)
        )

        required_connection_v2_type_2 = cls(
            destination_endpoint=destination_endpoint,
            port=port,
            protocol=protocol,
            service_arn=service_arn,
            state=state,
            reachability_adapter_id=reachability_adapter_id,
        )

        required_connection_v2_type_2.additional_properties = d
        return required_connection_v2_type_2

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
