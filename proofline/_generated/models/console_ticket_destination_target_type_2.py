from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ConsoleTicketDestinationTargetType2")


@_attrs_define
class ConsoleTicketDestinationTargetType2:
    """
    Attributes:
        close_state_id (UUID):
        connection_id (UUID):
        kind (Literal['LINEAR']):
        team_id (UUID):
    """

    close_state_id: UUID
    connection_id: UUID
    kind: Literal["LINEAR"]
    team_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        close_state_id = str(self.close_state_id)

        connection_id = str(self.connection_id)

        kind = self.kind

        team_id = str(self.team_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "close_state_id": close_state_id,
                "connection_id": connection_id,
                "kind": kind,
                "team_id": team_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        close_state_id = UUID(d.pop("close_state_id"))

        connection_id = UUID(d.pop("connection_id"))

        kind = cast(Literal["LINEAR"], d.pop("kind"))
        if kind != "LINEAR":
            raise ValueError(f"kind must match const 'LINEAR', got '{kind}'")

        team_id = UUID(d.pop("team_id"))

        console_ticket_destination_target_type_2 = cls(
            close_state_id=close_state_id,
            connection_id=connection_id,
            kind=kind,
            team_id=team_id,
        )

        console_ticket_destination_target_type_2.additional_properties = d
        return console_ticket_destination_target_type_2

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
