from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.azure_monitor_refusal import AzureMonitorRefusal


T = TypeVar("T", bound="AzureMonitorIntake")


@_attrs_define
class AzureMonitorIntake:
    """An unrevoked intake, listed without its credential.

    Attributes:
        created_at (datetime.datetime):
        id (UUID):
        latest_refusal (AzureMonitorRefusal | None | Unset): The newest refusal still in force since the intake last
            opened an
             investigation, if any. A `CONNECTION_UNAVAILABLE` refusal is no longer
             in force once the connection serves the environment under a
             verification later than the refusal.
    """

    created_at: datetime.datetime
    id: UUID
    latest_refusal: AzureMonitorRefusal | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.azure_monitor_refusal import AzureMonitorRefusal  # noqa: PLC0415

        created_at = self.created_at.isoformat()

        id = str(self.id)

        latest_refusal: dict[str, Any] | None | Unset
        if isinstance(self.latest_refusal, Unset):
            latest_refusal = UNSET
        elif isinstance(self.latest_refusal, AzureMonitorRefusal):
            latest_refusal = self.latest_refusal.to_dict()
        else:
            latest_refusal = self.latest_refusal

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "id": id,
            }
        )
        if latest_refusal is not UNSET:
            field_dict["latest_refusal"] = latest_refusal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.azure_monitor_refusal import AzureMonitorRefusal  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        id = UUID(d.pop("id"))

        def _parse_latest_refusal(data: object) -> AzureMonitorRefusal | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_refusal_type_0 = AzureMonitorRefusal.from_dict(data)

                return latest_refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AzureMonitorRefusal | None | Unset, data)

        latest_refusal = _parse_latest_refusal(d.pop("latest_refusal", UNSET))

        azure_monitor_intake = cls(
            created_at=created_at,
            id=id,
            latest_refusal=latest_refusal,
        )

        azure_monitor_intake.additional_properties = d
        return azure_monitor_intake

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
