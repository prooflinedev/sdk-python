from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agentic_qa_discovery_status import AgenticQaDiscoveryStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgenticQaSettings")


@_attrs_define
class AgenticQaSettings:
    """The organization's switch and the latest discovery since it was turned on.

    Attributes:
        configured (bool): Whether a person saved the switch. False means `enabled` reports the
             organization's setups, not a choice.
        enabled (bool): Whether Agentic QA runs scheduled and deployment checks on its own.
             Before anyone saves the switch, true when the organization has an
             unarchived setup.
        timezone (str): The IANA zone inferred schedules occur in.
        updated_at (datetime.datetime | None | Unset): When the switch was last saved; absent before the first save.
        discovery (AgenticQaDiscoveryStatus | None | Unset): Absent when the switch is off or no sync has been recorded.
        daily_cap_credits (int | Unset): Whole credits available per local day for automatic run admission. Default:
            600.
    """

    configured: bool
    enabled: bool
    timezone: str
    updated_at: datetime.datetime | None | Unset = UNSET
    discovery: AgenticQaDiscoveryStatus | None | Unset = UNSET
    daily_cap_credits: int | Unset = 600
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configured = self.configured

        enabled = self.enabled

        timezone = self.timezone

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        discovery: None | str | Unset
        if isinstance(self.discovery, Unset):
            discovery = UNSET
        elif isinstance(self.discovery, AgenticQaDiscoveryStatus):
            discovery = self.discovery.value
        else:
            discovery = self.discovery

        daily_cap_credits = self.daily_cap_credits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "configured": configured,
                "enabled": enabled,
                "timezone": timezone,
            }
        )
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if discovery is not UNSET:
            field_dict["discovery"] = discovery
        if daily_cap_credits is not UNSET:
            field_dict["daily_cap_credits"] = daily_cap_credits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        configured = d.pop("configured")

        enabled = d.pop("enabled")

        timezone = d.pop("timezone")

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        def _parse_discovery(data: object) -> AgenticQaDiscoveryStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                discovery_type_0 = AgenticQaDiscoveryStatus(data)

                return discovery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgenticQaDiscoveryStatus | None | Unset, data)

        discovery = _parse_discovery(d.pop("discovery", UNSET))

        daily_cap_credits = d.pop("daily_cap_credits", UNSET)

        agentic_qa_settings = cls(
            configured=configured,
            enabled=enabled,
            timezone=timezone,
            updated_at=updated_at,
            discovery=discovery,
            daily_cap_credits=daily_cap_credits,
        )

        agentic_qa_settings.additional_properties = d
        return agentic_qa_settings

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
