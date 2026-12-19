from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.spend_limit_crossing_view import SpendLimitCrossingView


T = TypeVar("T", bound="SpendLimitView")


@_attrs_define
class SpendLimitView:
    """
    Attributes:
        alert_thresholds (list[int]): The percentages of the limit whose crossing alerts, lowest first.
        crossings (list[SpendLimitCrossingView]): The alert thresholds this month's charges passed at the limit's
             current size, lowest first. Each is recorded once, by the charge that
             passed it, and stays recorded after the threshold is removed.
        enforcement (Literal['ALERT_ONLY'] | Literal['REFUSE_NEW_REVIEWS']): What a reached limit does.
        limit_credits (int):
        reached (bool): This month's charges have reached the limit. Under
             `REFUSE_NEW_REVIEWS`, new reviews in this scope refuse to start.
        spent_microcredits (int):
        full_name (None | str | Unset): Current display metadata of the repository.
        github_team_id (int | None | Unset): Set for a team's limit, which counts the charges recorded while the
             review's author was a member of the team.
        repository_id (None | Unset | UUID): Set for a repository's limit, which counts the charges recorded for
             its pull request and patch reviews. Absent with `github_team_id` for
             the organization's own limit, which counts every charge.
        team_name (None | str | Unset): Current display metadata of the team.
    """

    alert_thresholds: list[int]
    crossings: list[SpendLimitCrossingView]
    enforcement: Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"]
    limit_credits: int
    reached: bool
    spent_microcredits: int
    full_name: None | str | Unset = UNSET
    github_team_id: int | None | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    team_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert_thresholds = self.alert_thresholds

        crossings = []
        for crossings_item_data in self.crossings:
            crossings_item = crossings_item_data.to_dict()
            crossings.append(crossings_item)

        enforcement: Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"]
        enforcement = self.enforcement

        limit_credits = self.limit_credits

        reached = self.reached

        spent_microcredits = self.spent_microcredits

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        github_team_id: int | None | Unset
        if isinstance(self.github_team_id, Unset):
            github_team_id = UNSET
        else:
            github_team_id = self.github_team_id

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        team_name: None | str | Unset
        if isinstance(self.team_name, Unset):
            team_name = UNSET
        else:
            team_name = self.team_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alert_thresholds": alert_thresholds,
                "crossings": crossings,
                "enforcement": enforcement,
                "limit_credits": limit_credits,
                "reached": reached,
                "spent_microcredits": spent_microcredits,
            }
        )
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if github_team_id is not UNSET:
            field_dict["github_team_id"] = github_team_id
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if team_name is not UNSET:
            field_dict["team_name"] = team_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.spend_limit_crossing_view import SpendLimitCrossingView  # noqa: PLC0415

        d = dict(src_dict)
        alert_thresholds = cast(list[int], d.pop("alert_thresholds"))

        crossings = []
        _crossings = d.pop("crossings")
        for crossings_item_data in _crossings:
            crossings_item = SpendLimitCrossingView.from_dict(crossings_item_data)

            crossings.append(crossings_item)

        def _parse_enforcement(
            data: object,
        ) -> Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"]:
            try:
                if not (type(data) is str and data == "ALERT_ONLY"):
                    raise TypeError()
                componentsschemas_spend_limit_enforcement_type_0 = cast(Literal["ALERT_ONLY"], data)
                if componentsschemas_spend_limit_enforcement_type_0 != "ALERT_ONLY":
                    raise ValueError(
                        f"/components/schemas/SpendLimitEnforcement_type_0 must match const 'ALERT_ONLY', got '{componentsschemas_spend_limit_enforcement_type_0}'"
                    )
                return componentsschemas_spend_limit_enforcement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "REFUSE_NEW_REVIEWS"):
                raise TypeError()
            componentsschemas_spend_limit_enforcement_type_1 = cast(
                Literal["REFUSE_NEW_REVIEWS"], data
            )
            if componentsschemas_spend_limit_enforcement_type_1 != "REFUSE_NEW_REVIEWS":
                raise ValueError(
                    f"/components/schemas/SpendLimitEnforcement_type_1 must match const 'REFUSE_NEW_REVIEWS', got '{componentsschemas_spend_limit_enforcement_type_1}'"
                )
            return componentsschemas_spend_limit_enforcement_type_1

        enforcement = _parse_enforcement(d.pop("enforcement"))

        limit_credits = d.pop("limit_credits")

        reached = d.pop("reached")

        spent_microcredits = d.pop("spent_microcredits")

        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("full_name", UNSET))

        def _parse_github_team_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        github_team_id = _parse_github_team_id(d.pop("github_team_id", UNSET))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        def _parse_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_name = _parse_team_name(d.pop("team_name", UNSET))

        spend_limit_view = cls(
            alert_thresholds=alert_thresholds,
            crossings=crossings,
            enforcement=enforcement,
            limit_credits=limit_credits,
            reached=reached,
            spent_microcredits=spent_microcredits,
            full_name=full_name,
            github_team_id=github_team_id,
            repository_id=repository_id,
            team_name=team_name,
        )

        spend_limit_view.additional_properties = d
        return spend_limit_view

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
