from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConsoleTicketDestinationTargetType1")


@_attrs_define
class ConsoleTicketDestinationTargetType1:
    """
    Attributes:
        close_transition_id (str):
        connection_id (UUID):
        kind (Literal['JIRA']):
        project_id (str):
        site_id (None | str | Unset): The Jira Cloud site's cloudId.
    """

    close_transition_id: str
    connection_id: UUID
    kind: Literal["JIRA"]
    project_id: str
    site_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        close_transition_id = self.close_transition_id

        connection_id = str(self.connection_id)

        kind = self.kind

        project_id = self.project_id

        site_id: None | str | Unset
        if isinstance(self.site_id, Unset):
            site_id = UNSET
        else:
            site_id = self.site_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "close_transition_id": close_transition_id,
                "connection_id": connection_id,
                "kind": kind,
                "project_id": project_id,
            }
        )
        if site_id is not UNSET:
            field_dict["site_id"] = site_id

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

        def _parse_site_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        site_id = _parse_site_id(d.pop("site_id", UNSET))

        console_ticket_destination_target_type_1 = cls(
            close_transition_id=close_transition_id,
            connection_id=connection_id,
            kind=kind,
            project_id=project_id,
            site_id=site_id,
        )

        console_ticket_destination_target_type_1.additional_properties = d
        return console_ticket_destination_target_type_1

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
