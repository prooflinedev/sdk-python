from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CloudMonitoringRefusal")


@_attrs_define
class CloudMonitoringRefusal:
    """A refused delivery: why, and when the newest one of that reason arrived.

    Attributes:
        reason (Literal['OUTSIDE_PROJECT']): Why an authenticated, well-formed delivery opened nothing.
        refused_at (datetime.datetime):
    """

    reason: Literal["OUTSIDE_PROJECT"]
    refused_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: Literal["OUTSIDE_PROJECT"]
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

        def _parse_reason(data: object) -> Literal["OUTSIDE_PROJECT"]:
            if not (type(data) is str and data == "OUTSIDE_PROJECT"):
                raise TypeError()
            componentsschemas_cloud_monitoring_refusal_reason_type_0 = cast(
                Literal["OUTSIDE_PROJECT"], data
            )
            if componentsschemas_cloud_monitoring_refusal_reason_type_0 != "OUTSIDE_PROJECT":
                raise ValueError(
                    f"/components/schemas/CloudMonitoringRefusalReason_type_0 must match const 'OUTSIDE_PROJECT', got '{componentsschemas_cloud_monitoring_refusal_reason_type_0}'"
                )
            return componentsschemas_cloud_monitoring_refusal_reason_type_0

        reason = _parse_reason(d.pop("reason"))

        refused_at = datetime.datetime.fromisoformat(d.pop("refused_at"))

        cloud_monitoring_refusal = cls(
            reason=reason,
            refused_at=refused_at,
        )

        cloud_monitoring_refusal.additional_properties = d
        return cloud_monitoring_refusal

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
