from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationBilling")


@_attrs_define
class OrganizationBilling:
    """
    Attributes:
        period_start (datetime.datetime): The first instant of the calendar month in progress, UTC. Spend counts
             the charges made since then.
        used_microcredits (int): Credits charged to the organization this month, in millionths of a
             credit, as the organization's monthly limit counts them.
        monthly_credit_limit (int | None | Unset): The organization's monthly limit in credits, or null when it has
             none. Repository and team limits are not reported here.
    """

    period_start: datetime.datetime
    used_microcredits: int
    monthly_credit_limit: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period_start = self.period_start.isoformat()

        used_microcredits = self.used_microcredits

        monthly_credit_limit: int | None | Unset
        if isinstance(self.monthly_credit_limit, Unset):
            monthly_credit_limit = UNSET
        else:
            monthly_credit_limit = self.monthly_credit_limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "period_start": period_start,
                "used_microcredits": used_microcredits,
            }
        )
        if monthly_credit_limit is not UNSET:
            field_dict["monthly_credit_limit"] = monthly_credit_limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        used_microcredits = d.pop("used_microcredits")

        def _parse_monthly_credit_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        monthly_credit_limit = _parse_monthly_credit_limit(d.pop("monthly_credit_limit", UNSET))

        organization_billing = cls(
            period_start=period_start,
            used_microcredits=used_microcredits,
            monthly_credit_limit=monthly_credit_limit,
        )

        organization_billing.additional_properties = d
        return organization_billing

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
