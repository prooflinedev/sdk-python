from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.audit_cadence_create_interval_minutes_type_1 import (
    AuditCadenceCreateIntervalMinutesType1,
)
from ..models.audit_cadence_create_interval_minutes_type_2_type_1 import (
    AuditCadenceCreateIntervalMinutesType2Type1,
)
from ..models.audit_cadence_create_interval_minutes_type_3_type_1 import (
    AuditCadenceCreateIntervalMinutesType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditCadenceCreate")


@_attrs_define
class AuditCadenceCreate:
    """A new scheduled review: the repository it reviews, the branch whose
    pushes refresh its whole-repository review, the ended code-only
    whole-repository review the first refresh relates to, and the credits each
    refresh and each month's refreshes may be given.

       Attributes:
           baseline_review_id (UUID): A code-only whole-repository review of the repository that ended
                `COMPLETED` or `INCOMPLETE`. The first refresh relates every finding of an
                incomplete baseline that it did not examine as not examined.
           branch (str): The branch name without `refs/heads/`, such as `release/2026-11`.
           monthly_budget_credits (int):
           refresh_budget_credits (int): As [`AuditCadenceConfig`] describes it.
           repository_id (UUID):
           enabled (bool | None | Unset):
           interval_minutes (AuditCadenceCreateIntervalMinutesType1 | AuditCadenceCreateIntervalMinutesType2Type1 |
               AuditCadenceCreateIntervalMinutesType3Type1 | None | Unset): Refresh interval in minutes, 15 or 60. Defaults to
               15.
    """

    baseline_review_id: UUID
    branch: str
    monthly_budget_credits: int
    refresh_budget_credits: int
    repository_id: UUID
    enabled: bool | None | Unset = UNSET
    interval_minutes: (
        AuditCadenceCreateIntervalMinutesType1
        | AuditCadenceCreateIntervalMinutesType2Type1
        | AuditCadenceCreateIntervalMinutesType3Type1
        | None
        | Unset
    ) = UNSET

    def to_dict(self) -> dict[str, Any]:
        baseline_review_id = str(self.baseline_review_id)

        branch = self.branch

        monthly_budget_credits = self.monthly_budget_credits

        refresh_budget_credits = self.refresh_budget_credits

        repository_id = str(self.repository_id)

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        interval_minutes: int | None | Unset
        if isinstance(self.interval_minutes, Unset):
            interval_minutes = UNSET
        elif isinstance(self.interval_minutes, AuditCadenceCreateIntervalMinutesType1):
            interval_minutes = self.interval_minutes.value
        elif isinstance(self.interval_minutes, AuditCadenceCreateIntervalMinutesType2Type1):
            interval_minutes = self.interval_minutes.value
        elif isinstance(self.interval_minutes, AuditCadenceCreateIntervalMinutesType3Type1):
            interval_minutes = self.interval_minutes.value
        else:
            interval_minutes = self.interval_minutes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "baseline_review_id": baseline_review_id,
                "branch": branch,
                "monthly_budget_credits": monthly_budget_credits,
                "refresh_budget_credits": refresh_budget_credits,
                "repository_id": repository_id,
            }
        )
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if interval_minutes is not UNSET:
            field_dict["interval_minutes"] = interval_minutes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        baseline_review_id = UUID(d.pop("baseline_review_id"))

        branch = d.pop("branch")

        monthly_budget_credits = d.pop("monthly_budget_credits")

        refresh_budget_credits = d.pop("refresh_budget_credits")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enabled = _parse_enabled(d.pop("enabled", UNSET))

        def _parse_interval_minutes(
            data: object,
        ) -> (
            AuditCadenceCreateIntervalMinutesType1
            | AuditCadenceCreateIntervalMinutesType2Type1
            | AuditCadenceCreateIntervalMinutesType3Type1
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, int):
                    raise TypeError()
                interval_minutes_type_1 = AuditCadenceCreateIntervalMinutesType1(data)

                return interval_minutes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                interval_minutes_type_2_type_1 = AuditCadenceCreateIntervalMinutesType2Type1(data)

                return interval_minutes_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                interval_minutes_type_3_type_1 = AuditCadenceCreateIntervalMinutesType3Type1(data)

                return interval_minutes_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                AuditCadenceCreateIntervalMinutesType1
                | AuditCadenceCreateIntervalMinutesType2Type1
                | AuditCadenceCreateIntervalMinutesType3Type1
                | None
                | Unset,
                data,
            )

        interval_minutes = _parse_interval_minutes(d.pop("interval_minutes", UNSET))

        audit_cadence_create = cls(
            baseline_review_id=baseline_review_id,
            branch=branch,
            monthly_budget_credits=monthly_budget_credits,
            refresh_budget_credits=refresh_budget_credits,
            repository_id=repository_id,
            enabled=enabled,
            interval_minutes=interval_minutes,
        )

        return audit_cadence_create
