from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sentry_alert_refusal_cause import SentryAlertRefusalCause

T = TypeVar("T", bound="SentryAlertRefusal")


@_attrs_define
class SentryAlertRefusal:
    """An alert the connection refused.

    Attributes:
        alerted_at (datetime.datetime): When Sentry says the alerting event happened.
        cause (SentryAlertRefusalCause): Why a connection refused an alert: it serves no environment, or several,
             so the alert names no environment to investigate; or the alert is a
             metric alert, which Proofline does not investigate.
        linked_environments (int): How many environments the connection served when it refused an
             issue alert; 0 for a metric alert, which no link decides.
        refused_at (datetime.datetime):
    """

    alerted_at: datetime.datetime
    cause: SentryAlertRefusalCause
    linked_environments: int
    refused_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alerted_at = self.alerted_at.isoformat()

        cause = self.cause.value

        linked_environments = self.linked_environments

        refused_at = self.refused_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "alerted_at": alerted_at,
                "cause": cause,
                "linked_environments": linked_environments,
                "refused_at": refused_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        alerted_at = datetime.datetime.fromisoformat(d.pop("alerted_at"))

        cause = SentryAlertRefusalCause(d.pop("cause"))

        linked_environments = d.pop("linked_environments")

        refused_at = datetime.datetime.fromisoformat(d.pop("refused_at"))

        sentry_alert_refusal = cls(
            alerted_at=alerted_at,
            cause=cause,
            linked_environments=linked_environments,
            refused_at=refused_at,
        )

        sentry_alert_refusal.additional_properties = d
        return sentry_alert_refusal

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
