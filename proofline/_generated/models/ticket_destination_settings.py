from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ticket_destination_qa_issue_settings import TicketDestinationQaIssueSettings


T = TypeVar("T", bound="TicketDestinationSettings")


@_attrs_define
class TicketDestinationSettings:
    """What an administrator may change after creation.

    Attributes:
        daily_cap (int): New tickets per UTC day, from 1 to 50.
        enabled (bool):
        name (str):
        description (str | Unset): What belongs in this destination, in the administrator's words.
             Routing reads it as the destination's criteria. Default: ''.
        is_default (bool | Unset): The organization's fallback destination. Saving one default clears
             the previous one. Default: False.
        labels (list[str] | Unset): Labels each ticket gets, at most 10.
        owner_team_github_id (int | None | Unset): The owner team this destination serves, by stable GitHub team ID.
        qa_issue (None | TicketDestinationQaIssueSettings | Unset): Optional on writes so existing clients leave the
            saved choices in place.
    """

    daily_cap: int
    enabled: bool
    name: str
    description: str | Unset = ""
    is_default: bool | Unset = False
    labels: list[str] | Unset = UNSET
    owner_team_github_id: int | None | Unset = UNSET
    qa_issue: None | TicketDestinationQaIssueSettings | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.ticket_destination_qa_issue_settings import TicketDestinationQaIssueSettings  # noqa: PLC0415

        daily_cap = self.daily_cap

        enabled = self.enabled

        name = self.name

        description = self.description

        is_default = self.is_default

        labels: list[str] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels

        owner_team_github_id: int | None | Unset
        if isinstance(self.owner_team_github_id, Unset):
            owner_team_github_id = UNSET
        else:
            owner_team_github_id = self.owner_team_github_id

        qa_issue: dict[str, Any] | None | Unset
        if isinstance(self.qa_issue, Unset):
            qa_issue = UNSET
        elif isinstance(self.qa_issue, TicketDestinationQaIssueSettings):
            qa_issue = self.qa_issue.to_dict()
        else:
            qa_issue = self.qa_issue

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "daily_cap": daily_cap,
                "enabled": enabled,
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if is_default is not UNSET:
            field_dict["is_default"] = is_default
        if labels is not UNSET:
            field_dict["labels"] = labels
        if owner_team_github_id is not UNSET:
            field_dict["owner_team_github_id"] = owner_team_github_id
        if qa_issue is not UNSET:
            field_dict["qa_issue"] = qa_issue

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.ticket_destination_qa_issue_settings import TicketDestinationQaIssueSettings  # noqa: PLC0415

        d = dict(src_dict)
        daily_cap = d.pop("daily_cap")

        enabled = d.pop("enabled")

        name = d.pop("name")

        description = d.pop("description", UNSET)

        is_default = d.pop("is_default", UNSET)

        labels = cast(list[str], d.pop("labels", UNSET))

        def _parse_owner_team_github_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        owner_team_github_id = _parse_owner_team_github_id(d.pop("owner_team_github_id", UNSET))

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

        ticket_destination_settings = cls(
            daily_cap=daily_cap,
            enabled=enabled,
            name=name,
            description=description,
            is_default=is_default,
            labels=labels,
            owner_team_github_id=owner_team_github_id,
            qa_issue=qa_issue,
        )

        return ticket_destination_settings
