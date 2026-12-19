from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="TicketDestinationTargetInputType2")


@_attrs_define
class TicketDestinationTargetInputType2:
    """A Linear team and the workflow state a closed ticket moves to.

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

    def to_dict(self) -> dict[str, Any]:
        close_state_id = str(self.close_state_id)

        connection_id = str(self.connection_id)

        kind = self.kind

        team_id = str(self.team_id)

        field_dict: dict[str, Any] = {}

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

        ticket_destination_target_input_type_2 = cls(
            close_state_id=close_state_id,
            connection_id=connection_id,
            kind=kind,
            team_id=team_id,
        )

        return ticket_destination_target_input_type_2
