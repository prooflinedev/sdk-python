from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="TicketDestinationTargetInputType1")


@_attrs_define
class TicketDestinationTargetInputType1:
    """A Jira project, by its numeric ID, and the workflow transition that
    closes a ticket.

       Attributes:
           close_transition_id (str):
           connection_id (UUID):
           kind (Literal['JIRA']):
           project_id (str):
    """

    close_transition_id: str
    connection_id: UUID
    kind: Literal["JIRA"]
    project_id: str

    def to_dict(self) -> dict[str, Any]:
        close_transition_id = self.close_transition_id

        connection_id = str(self.connection_id)

        kind = self.kind

        project_id = self.project_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "close_transition_id": close_transition_id,
                "connection_id": connection_id,
                "kind": kind,
                "project_id": project_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        close_transition_id = d.pop("close_transition_id")

        connection_id = UUID(d.pop("connection_id"))

        kind = cast(Literal["JIRA"], d.pop("kind"))
        if kind != "JIRA":
            raise ValueError(f"kind must match const 'JIRA', got '{kind}'")

        project_id = d.pop("project_id")

        ticket_destination_target_input_type_1 = cls(
            close_transition_id=close_transition_id,
            connection_id=connection_id,
            kind=kind,
            project_id=project_id,
        )

        return ticket_destination_target_input_type_1
