from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SpendLimitUpdate")


@_attrs_define
class SpendLimitUpdate:
    """
    Attributes:
        alert_thresholds (list[int] | None | Unset): The percentages of the limit whose crossing alerts: at least one
            whole
             number from 1 to 100, listed once each, lowest first. Absent keeps a
             limit's current list, and a new limit alerts at 50, 80 and 100.
        enforcement (Literal['ALERT_ONLY'] | Literal['REFUSE_NEW_REVIEWS'] | None | Unset): What reaching the limit
            does. Absent keeps a limit's current choice,
             and a new limit refuses new reviews.
        github_team_id (int | None | Unset): The GitHub team to limit, by its stable ID in this organization.
        limit_credits (int | None | Unset): The monthly limit in credits; absent to remove the limit.
        repository_id (None | Unset | UUID): The repository to limit. Absent, with `github_team_id` absent, for the
             organization's own limit.
    """

    alert_thresholds: list[int] | None | Unset = UNSET
    enforcement: Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"] | None | Unset = UNSET
    github_team_id: int | None | Unset = UNSET
    limit_credits: int | None | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alert_thresholds: list[int] | None | Unset
        if isinstance(self.alert_thresholds, Unset):
            alert_thresholds = UNSET
        elif isinstance(self.alert_thresholds, list):
            alert_thresholds = self.alert_thresholds

        else:
            alert_thresholds = self.alert_thresholds

        enforcement: Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"] | None | Unset
        if isinstance(self.enforcement, Unset):
            enforcement = UNSET
        else:
            enforcement = self.enforcement

        github_team_id: int | None | Unset
        if isinstance(self.github_team_id, Unset):
            github_team_id = UNSET
        else:
            github_team_id = self.github_team_id

        limit_credits: int | None | Unset
        if isinstance(self.limit_credits, Unset):
            limit_credits = UNSET
        else:
            limit_credits = self.limit_credits

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alert_thresholds is not UNSET:
            field_dict["alert_thresholds"] = alert_thresholds
        if enforcement is not UNSET:
            field_dict["enforcement"] = enforcement
        if github_team_id is not UNSET:
            field_dict["github_team_id"] = github_team_id
        if limit_credits is not UNSET:
            field_dict["limit_credits"] = limit_credits
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_alert_thresholds(data: object) -> list[int] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                alert_thresholds_type_0 = cast(list[int], data)

                return alert_thresholds_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[int] | None | Unset, data)

        alert_thresholds = _parse_alert_thresholds(d.pop("alert_thresholds", UNSET))

        def _parse_enforcement(
            data: object,
        ) -> Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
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
            try:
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
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Literal["ALERT_ONLY"] | Literal["REFUSE_NEW_REVIEWS"] | None | Unset, data)

        enforcement = _parse_enforcement(d.pop("enforcement", UNSET))

        def _parse_github_team_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        github_team_id = _parse_github_team_id(d.pop("github_team_id", UNSET))

        def _parse_limit_credits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit_credits = _parse_limit_credits(d.pop("limit_credits", UNSET))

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

        spend_limit_update = cls(
            alert_thresholds=alert_thresholds,
            enforcement=enforcement,
            github_team_id=github_team_id,
            limit_credits=limit_credits,
            repository_id=repository_id,
        )

        spend_limit_update.additional_properties = d
        return spend_limit_update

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
