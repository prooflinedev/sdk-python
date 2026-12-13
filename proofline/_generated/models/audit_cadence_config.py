from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.audit_cadence_config_interval_minutes_type_1 import (
    AuditCadenceConfigIntervalMinutesType1,
)
from ..models.audit_cadence_config_interval_minutes_type_2_type_1 import (
    AuditCadenceConfigIntervalMinutesType2Type1,
)
from ..models.audit_cadence_config_interval_minutes_type_3_type_1 import (
    AuditCadenceConfigIntervalMinutesType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditCadenceConfig")


@_attrs_define
class AuditCadenceConfig:
    """A cadence's limits and whether it fires. `PATCH` replaces them; the
    repository, branch and baseline of a cadence never change.

       Attributes:
           monthly_budget_credits (int): What the cadence's refreshes may be given together in one UTC calendar
                month, from `refresh_budget_credits` to 1,000,000,000.
           refresh_budget_credits (int): The credit cap of each refresh, 1 to 1,000,000,000, and at most the
                credits the organization lets one whole-repository review be given.
           enabled (bool | None | Unset): Whether the cadence fires. Absent means it does.
           interval_minutes (AuditCadenceConfigIntervalMinutesType1 | AuditCadenceConfigIntervalMinutesType2Type1 |
               AuditCadenceConfigIntervalMinutesType3Type1 | None | Unset): Refresh interval in minutes, 15 or 60. Omit to keep
               the current interval.
    """

    monthly_budget_credits: int
    refresh_budget_credits: int
    enabled: bool | None | Unset = UNSET
    interval_minutes: (
        AuditCadenceConfigIntervalMinutesType1
        | AuditCadenceConfigIntervalMinutesType2Type1
        | AuditCadenceConfigIntervalMinutesType3Type1
        | None
        | Unset
    ) = UNSET

    def to_dict(self) -> dict[str, Any]:
        monthly_budget_credits = self.monthly_budget_credits

        refresh_budget_credits = self.refresh_budget_credits

        enabled: bool | None | Unset
        if isinstance(self.enabled, Unset):
            enabled = UNSET
        else:
            enabled = self.enabled

        interval_minutes: int | None | Unset
        if isinstance(self.interval_minutes, Unset):
            interval_minutes = UNSET
        elif isinstance(self.interval_minutes, AuditCadenceConfigIntervalMinutesType1):
            interval_minutes = self.interval_minutes.value
        elif isinstance(self.interval_minutes, AuditCadenceConfigIntervalMinutesType2Type1):
            interval_minutes = self.interval_minutes.value
        elif isinstance(self.interval_minutes, AuditCadenceConfigIntervalMinutesType3Type1):
            interval_minutes = self.interval_minutes.value
        else:
            interval_minutes = self.interval_minutes

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "monthly_budget_credits": monthly_budget_credits,
                "refresh_budget_credits": refresh_budget_credits,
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
        monthly_budget_credits = d.pop("monthly_budget_credits")

        refresh_budget_credits = d.pop("refresh_budget_credits")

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
            AuditCadenceConfigIntervalMinutesType1
            | AuditCadenceConfigIntervalMinutesType2Type1
            | AuditCadenceConfigIntervalMinutesType3Type1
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
                interval_minutes_type_1 = AuditCadenceConfigIntervalMinutesType1(data)

                return interval_minutes_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                interval_minutes_type_2_type_1 = AuditCadenceConfigIntervalMinutesType2Type1(data)

                return interval_minutes_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, int):
                    raise TypeError()
                interval_minutes_type_3_type_1 = AuditCadenceConfigIntervalMinutesType3Type1(data)

                return interval_minutes_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                AuditCadenceConfigIntervalMinutesType1
                | AuditCadenceConfigIntervalMinutesType2Type1
                | AuditCadenceConfigIntervalMinutesType3Type1
                | None
                | Unset,
                data,
            )

        interval_minutes = _parse_interval_minutes(d.pop("interval_minutes", UNSET))

        audit_cadence_config = cls(
            monthly_budget_credits=monthly_budget_credits,
            refresh_budget_credits=refresh_budget_credits,
            enabled=enabled,
            interval_minutes=interval_minutes,
        )

        return audit_cadence_config
