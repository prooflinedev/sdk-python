from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.spend_limit_team_view import SpendLimitTeamView
    from ..models.spend_limit_view import SpendLimitView


T = TypeVar("T", bound="SpendLimitsView")


@_attrs_define
class SpendLimitsView:
    """
    Attributes:
        limits (list[SpendLimitView]): The organization's limit first, then repositories by name, then teams
             by name.
        period_start (datetime.datetime): The first instant of the calendar month in progress, UTC. Limits count
             the charges made since then.
        teams (list[SpendLimitTeamView]): The organization's active GitHub teams, by name: the teams a limit can
             name.
    """

    limits: list[SpendLimitView]
    period_start: datetime.datetime
    teams: list[SpendLimitTeamView]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        limits = []
        for limits_item_data in self.limits:
            limits_item = limits_item_data.to_dict()
            limits.append(limits_item)

        period_start = self.period_start.isoformat()

        teams = []
        for teams_item_data in self.teams:
            teams_item = teams_item_data.to_dict()
            teams.append(teams_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "limits": limits,
                "period_start": period_start,
                "teams": teams,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.spend_limit_team_view import SpendLimitTeamView  # noqa: PLC0415
        from ..models.spend_limit_view import SpendLimitView  # noqa: PLC0415

        d = dict(src_dict)
        limits = []
        _limits = d.pop("limits")
        for limits_item_data in _limits:
            limits_item = SpendLimitView.from_dict(limits_item_data)

            limits.append(limits_item)

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        teams = []
        _teams = d.pop("teams")
        for teams_item_data in _teams:
            teams_item = SpendLimitTeamView.from_dict(teams_item_data)

            teams.append(teams_item)

        spend_limits_view = cls(
            limits=limits,
            period_start=period_start,
            teams=teams,
        )

        spend_limits_view.additional_properties = d
        return spend_limits_view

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
