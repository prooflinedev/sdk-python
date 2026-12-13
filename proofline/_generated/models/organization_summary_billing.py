from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OrganizationSummaryBilling")


@_attrs_define
class OrganizationSummaryBilling:
    """
    Attributes:
        credit_balance_microcredits (int): The shared credit balance, in millionths of a credit. 1 credit is
             1 US cent.
        plan (str): The current period's plan name, such as `Free` or `Team`.
        seats_available (int): Developers Proofline has seen who hold no seat and can be given one.
        seats_used (int): Developers who hold a seat.
    """

    credit_balance_microcredits: int
    plan: str
    seats_available: int
    seats_used: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credit_balance_microcredits = self.credit_balance_microcredits

        plan = self.plan

        seats_available = self.seats_available

        seats_used = self.seats_used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credit_balance_microcredits": credit_balance_microcredits,
                "plan": plan,
                "seats_available": seats_available,
                "seats_used": seats_used,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        credit_balance_microcredits = d.pop("credit_balance_microcredits")

        plan = d.pop("plan")

        seats_available = d.pop("seats_available")

        seats_used = d.pop("seats_used")

        organization_summary_billing = cls(
            credit_balance_microcredits=credit_balance_microcredits,
            plan=plan,
            seats_available=seats_available,
            seats_used=seats_used,
        )

        organization_summary_billing.additional_properties = d
        return organization_summary_billing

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
