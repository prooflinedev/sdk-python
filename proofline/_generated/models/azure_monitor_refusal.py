from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AzureMonitorRefusal")


@_attrs_define
class AzureMonitorRefusal:
    """A refused delivery: why, and when the newest one of that reason arrived.

    Attributes:
        reason (Literal['CONNECTION_UNAVAILABLE'] | Literal['OUTSIDE_SUBSCRIPTION']): Why an authenticated delivery
            opened nothing.
        refused_at (datetime.datetime):
    """

    reason: Literal["CONNECTION_UNAVAILABLE"] | Literal["OUTSIDE_SUBSCRIPTION"]
    refused_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: Literal["CONNECTION_UNAVAILABLE"] | Literal["OUTSIDE_SUBSCRIPTION"]
        reason = self.reason

        refused_at = self.refused_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "refused_at": refused_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_reason(
            data: object,
        ) -> Literal["CONNECTION_UNAVAILABLE"] | Literal["OUTSIDE_SUBSCRIPTION"]:
            try:
                if not (type(data) is str and data == "CONNECTION_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_azure_monitor_refusal_reason_type_0 = cast(
                    Literal["CONNECTION_UNAVAILABLE"], data
                )
                if (
                    componentsschemas_azure_monitor_refusal_reason_type_0
                    != "CONNECTION_UNAVAILABLE"
                ):
                    raise ValueError(
                        f"/components/schemas/AzureMonitorRefusalReason_type_0 must match const 'CONNECTION_UNAVAILABLE', got '{componentsschemas_azure_monitor_refusal_reason_type_0}'"
                    )
                return componentsschemas_azure_monitor_refusal_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "OUTSIDE_SUBSCRIPTION"):
                raise TypeError()
            componentsschemas_azure_monitor_refusal_reason_type_1 = cast(
                Literal["OUTSIDE_SUBSCRIPTION"], data
            )
            if componentsschemas_azure_monitor_refusal_reason_type_1 != "OUTSIDE_SUBSCRIPTION":
                raise ValueError(
                    f"/components/schemas/AzureMonitorRefusalReason_type_1 must match const 'OUTSIDE_SUBSCRIPTION', got '{componentsschemas_azure_monitor_refusal_reason_type_1}'"
                )
            return componentsschemas_azure_monitor_refusal_reason_type_1

        reason = _parse_reason(d.pop("reason"))

        refused_at = datetime.datetime.fromisoformat(d.pop("refused_at"))

        azure_monitor_refusal = cls(
            reason=reason,
            refused_at=refused_at,
        )

        azure_monitor_refusal.additional_properties = d
        return azure_monitor_refusal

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
