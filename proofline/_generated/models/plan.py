from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="Plan")


@_attrs_define
class Plan:
    """A seat plan: what one seat costs each month and the credits that seat's
    person gets each month. Every plan reviews with the same models.

       Attributes:
           id (str):
           monthly_credits_per_seat (int):
           name (str):
           usd_cents_per_seat (int):
    """

    id: str
    monthly_credits_per_seat: int
    name: str
    usd_cents_per_seat: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        monthly_credits_per_seat = self.monthly_credits_per_seat

        name = self.name

        usd_cents_per_seat = self.usd_cents_per_seat

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "monthly_credits_per_seat": monthly_credits_per_seat,
                "name": name,
                "usd_cents_per_seat": usd_cents_per_seat,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        monthly_credits_per_seat = d.pop("monthly_credits_per_seat")

        name = d.pop("name")

        usd_cents_per_seat = d.pop("usd_cents_per_seat")

        plan = cls(
            id=id,
            monthly_credits_per_seat=monthly_credits_per_seat,
            name=name,
            usd_cents_per_seat=usd_cents_per_seat,
        )

        plan.additional_properties = d
        return plan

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
