from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ticket_destination_readiness_type_0 import TicketDestinationReadinessType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.console_ticket_destination_target_type_0 import (
        ConsoleTicketDestinationTargetType0,
    )
    from ..models.console_ticket_destination_target_type_1 import (
        ConsoleTicketDestinationTargetType1,
    )
    from ..models.console_ticket_destination_target_type_2 import (
        ConsoleTicketDestinationTargetType2,
    )
    from ..models.console_ticket_destination_target_type_3 import (
        ConsoleTicketDestinationTargetType3,
    )
    from ..models.ticket_destination_owner_team import TicketDestinationOwnerTeam
    from ..models.ticket_destination_qa_issue_settings import TicketDestinationQaIssueSettings


T = TypeVar("T", bound="TicketDestination")


@_attrs_define
class TicketDestination:
    """
    Attributes:
        created_at (datetime.datetime):
        daily_cap (int):
        description (str):
        enabled (bool):
        id (UUID):
        is_default (bool):
        labels (list[str]):
        name (str):
        readiness (Literal['CONNECTION_INACTIVE'] | Literal['CONNECTION_LACKS_WRITE_SCOPE'] | Literal['DISABLED'] |
            Literal['REPOSITORY_UNAVAILABLE'] | TicketDestinationReadinessType0): Whether a destination can take a ticket
            now, and if not, why.
        target (ConsoleTicketDestinationTargetType0 | ConsoleTicketDestinationTargetType1 |
            ConsoleTicketDestinationTargetType2 | ConsoleTicketDestinationTargetType3):
        updated_at (datetime.datetime):
        owner_team (None | TicketDestinationOwnerTeam | Unset):
        qa_issue (None | TicketDestinationQaIssueSettings | Unset):
    """

    created_at: datetime.datetime
    daily_cap: int
    description: str
    enabled: bool
    id: UUID
    is_default: bool
    labels: list[str]
    name: str
    readiness: (
        Literal["CONNECTION_INACTIVE"]
        | Literal["CONNECTION_LACKS_WRITE_SCOPE"]
        | Literal["DISABLED"]
        | Literal["REPOSITORY_UNAVAILABLE"]
        | TicketDestinationReadinessType0
    )
    target: (
        ConsoleTicketDestinationTargetType0
        | ConsoleTicketDestinationTargetType1
        | ConsoleTicketDestinationTargetType2
        | ConsoleTicketDestinationTargetType3
    )
    updated_at: datetime.datetime
    owner_team: None | TicketDestinationOwnerTeam | Unset = UNSET
    qa_issue: None | TicketDestinationQaIssueSettings | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.console_ticket_destination_target_type_0 import (
            ConsoleTicketDestinationTargetType0,  # noqa: PLC0415
        )
        from ..models.console_ticket_destination_target_type_1 import (
            ConsoleTicketDestinationTargetType1,  # noqa: PLC0415
        )
        from ..models.console_ticket_destination_target_type_2 import (
            ConsoleTicketDestinationTargetType2,  # noqa: PLC0415
        )
        from ..models.ticket_destination_owner_team import TicketDestinationOwnerTeam  # noqa: PLC0415
        from ..models.ticket_destination_qa_issue_settings import TicketDestinationQaIssueSettings  # noqa: PLC0415

        created_at = self.created_at.isoformat()

        daily_cap = self.daily_cap

        description = self.description

        enabled = self.enabled

        id = str(self.id)

        is_default = self.is_default

        labels = self.labels

        name = self.name

        readiness: (
            Literal["CONNECTION_INACTIVE"]
            | Literal["CONNECTION_LACKS_WRITE_SCOPE"]
            | Literal["DISABLED"]
            | Literal["REPOSITORY_UNAVAILABLE"]
            | str
        )
        if isinstance(self.readiness, TicketDestinationReadinessType0):
            readiness = self.readiness.value
        else:
            readiness = self.readiness

        target: dict[str, Any]
        if isinstance(self.target, ConsoleTicketDestinationTargetType0):
            target = self.target.to_dict()
        elif isinstance(self.target, ConsoleTicketDestinationTargetType1):
            target = self.target.to_dict()
        elif isinstance(self.target, ConsoleTicketDestinationTargetType2):
            target = self.target.to_dict()
        else:
            target = self.target.to_dict()

        updated_at = self.updated_at.isoformat()

        owner_team: dict[str, Any] | None | Unset
        if isinstance(self.owner_team, Unset):
            owner_team = UNSET
        elif isinstance(self.owner_team, TicketDestinationOwnerTeam):
            owner_team = self.owner_team.to_dict()
        else:
            owner_team = self.owner_team

        qa_issue: dict[str, Any] | None | Unset
        if isinstance(self.qa_issue, Unset):
            qa_issue = UNSET
        elif isinstance(self.qa_issue, TicketDestinationQaIssueSettings):
            qa_issue = self.qa_issue.to_dict()
        else:
            qa_issue = self.qa_issue

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "daily_cap": daily_cap,
                "description": description,
                "enabled": enabled,
                "id": id,
                "is_default": is_default,
                "labels": labels,
                "name": name,
                "readiness": readiness,
                "target": target,
                "updated_at": updated_at,
            }
        )
        if owner_team is not UNSET:
            field_dict["owner_team"] = owner_team
        if qa_issue is not UNSET:
            field_dict["qa_issue"] = qa_issue

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.console_ticket_destination_target_type_0 import (
            ConsoleTicketDestinationTargetType0,  # noqa: PLC0415
        )
        from ..models.console_ticket_destination_target_type_1 import (
            ConsoleTicketDestinationTargetType1,  # noqa: PLC0415
        )
        from ..models.console_ticket_destination_target_type_2 import (
            ConsoleTicketDestinationTargetType2,  # noqa: PLC0415
        )
        from ..models.console_ticket_destination_target_type_3 import (
            ConsoleTicketDestinationTargetType3,  # noqa: PLC0415
        )
        from ..models.ticket_destination_owner_team import TicketDestinationOwnerTeam  # noqa: PLC0415
        from ..models.ticket_destination_qa_issue_settings import TicketDestinationQaIssueSettings  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        daily_cap = d.pop("daily_cap")

        description = d.pop("description")

        enabled = d.pop("enabled")

        id = UUID(d.pop("id"))

        is_default = d.pop("is_default")

        labels = cast(list[str], d.pop("labels"))

        name = d.pop("name")

        def _parse_readiness(
            data: object,
        ) -> (
            Literal["CONNECTION_INACTIVE"]
            | Literal["CONNECTION_LACKS_WRITE_SCOPE"]
            | Literal["DISABLED"]
            | Literal["REPOSITORY_UNAVAILABLE"]
            | TicketDestinationReadinessType0
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_ticket_destination_readiness_type_0 = (
                    TicketDestinationReadinessType0(data)
                )

                return componentsschemas_ticket_destination_readiness_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DISABLED"):
                    raise TypeError()
                componentsschemas_ticket_destination_readiness_type_1 = cast(
                    Literal["DISABLED"], data
                )
                if componentsschemas_ticket_destination_readiness_type_1 != "DISABLED":
                    raise ValueError(
                        f"/components/schemas/TicketDestinationReadiness_type_1 must match const 'DISABLED', got '{componentsschemas_ticket_destination_readiness_type_1}'"
                    )
                return componentsschemas_ticket_destination_readiness_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_ticket_destination_readiness_type_2 = cast(
                    Literal["REPOSITORY_UNAVAILABLE"], data
                )
                if (
                    componentsschemas_ticket_destination_readiness_type_2
                    != "REPOSITORY_UNAVAILABLE"
                ):
                    raise ValueError(
                        f"/components/schemas/TicketDestinationReadiness_type_2 must match const 'REPOSITORY_UNAVAILABLE', got '{componentsschemas_ticket_destination_readiness_type_2}'"
                    )
                return componentsschemas_ticket_destination_readiness_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CONNECTION_INACTIVE"):
                    raise TypeError()
                componentsschemas_ticket_destination_readiness_type_3 = cast(
                    Literal["CONNECTION_INACTIVE"], data
                )
                if componentsschemas_ticket_destination_readiness_type_3 != "CONNECTION_INACTIVE":
                    raise ValueError(
                        f"/components/schemas/TicketDestinationReadiness_type_3 must match const 'CONNECTION_INACTIVE', got '{componentsschemas_ticket_destination_readiness_type_3}'"
                    )
                return componentsschemas_ticket_destination_readiness_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "CONNECTION_LACKS_WRITE_SCOPE"):
                raise TypeError()
            componentsschemas_ticket_destination_readiness_type_4 = cast(
                Literal["CONNECTION_LACKS_WRITE_SCOPE"], data
            )
            if (
                componentsschemas_ticket_destination_readiness_type_4
                != "CONNECTION_LACKS_WRITE_SCOPE"
            ):
                raise ValueError(
                    f"/components/schemas/TicketDestinationReadiness_type_4 must match const 'CONNECTION_LACKS_WRITE_SCOPE', got '{componentsschemas_ticket_destination_readiness_type_4}'"
                )
            return componentsschemas_ticket_destination_readiness_type_4

        readiness = _parse_readiness(d.pop("readiness"))

        def _parse_target(
            data: object,
        ) -> (
            ConsoleTicketDestinationTargetType0
            | ConsoleTicketDestinationTargetType1
            | ConsoleTicketDestinationTargetType2
            | ConsoleTicketDestinationTargetType3
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_console_ticket_destination_target_type_0 = (
                    ConsoleTicketDestinationTargetType0.from_dict(data)
                )

                return componentsschemas_console_ticket_destination_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_console_ticket_destination_target_type_1 = (
                    ConsoleTicketDestinationTargetType1.from_dict(data)
                )

                return componentsschemas_console_ticket_destination_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_console_ticket_destination_target_type_2 = (
                    ConsoleTicketDestinationTargetType2.from_dict(data)
                )

                return componentsschemas_console_ticket_destination_target_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_console_ticket_destination_target_type_3 = (
                ConsoleTicketDestinationTargetType3.from_dict(data)
            )

            return componentsschemas_console_ticket_destination_target_type_3

        target = _parse_target(d.pop("target"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_owner_team(data: object) -> None | TicketDestinationOwnerTeam | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                owner_team_type_0 = TicketDestinationOwnerTeam.from_dict(data)

                return owner_team_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketDestinationOwnerTeam | Unset, data)

        owner_team = _parse_owner_team(d.pop("owner_team", UNSET))

        def _parse_qa_issue(data: object) -> None | TicketDestinationQaIssueSettings | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                qa_issue_type_0 = TicketDestinationQaIssueSettings.from_dict(data)

                return qa_issue_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TicketDestinationQaIssueSettings | Unset, data)

        qa_issue = _parse_qa_issue(d.pop("qa_issue", UNSET))

        ticket_destination = cls(
            created_at=created_at,
            daily_cap=daily_cap,
            description=description,
            enabled=enabled,
            id=id,
            is_default=is_default,
            labels=labels,
            name=name,
            readiness=readiness,
            target=target,
            updated_at=updated_at,
            owner_team=owner_team,
            qa_issue=qa_issue,
        )

        ticket_destination.additional_properties = d
        return ticket_destination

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
