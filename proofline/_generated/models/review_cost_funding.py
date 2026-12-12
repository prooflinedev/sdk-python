from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewCostFunding")


@_attrs_define
class ReviewCostFunding:
    """What paid for a run's credit cost, as Usage splits a day. The plan, hosted
    trial and organization parts add up to the cost. The own-key equivalent
    is reported separately.

       Attributes:
           free_review_microcredits (int): Paid by the Proofline-hosted trial, as recorded by the same organization's
                `free-review:{debit_id}` grants for the run's debits. Trials with a
                review cap use the same grant key format as earlier enrollments.
           organization_microcredits (int): Taken from the organization's shared credit balance.
           plan_microcredits (int): Paid by the workspace allowance or the author's seat.
           own_key_microcredits (int | None | Unset): The run's model usage on the organization's own provider key, priced
                at Proofline's credit tariff for comparison. It is reported apart from
                `cost_microcredits` and is no part of it. The provider bills that
                usage and it spends no credits; an own-key debit written before
                2026-10-07T02:48:06Z also reduced the organization's credit balance
                and is still reported here, not in the cost. Null when the run used
                no own key.
    """

    free_review_microcredits: int
    organization_microcredits: int
    plan_microcredits: int
    own_key_microcredits: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        free_review_microcredits = self.free_review_microcredits

        organization_microcredits = self.organization_microcredits

        plan_microcredits = self.plan_microcredits

        own_key_microcredits: int | None | Unset
        if isinstance(self.own_key_microcredits, Unset):
            own_key_microcredits = UNSET
        else:
            own_key_microcredits = self.own_key_microcredits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "free_review_microcredits": free_review_microcredits,
                "organization_microcredits": organization_microcredits,
                "plan_microcredits": plan_microcredits,
            }
        )
        if own_key_microcredits is not UNSET:
            field_dict["own_key_microcredits"] = own_key_microcredits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        free_review_microcredits = d.pop("free_review_microcredits")

        organization_microcredits = d.pop("organization_microcredits")

        plan_microcredits = d.pop("plan_microcredits")

        def _parse_own_key_microcredits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        own_key_microcredits = _parse_own_key_microcredits(d.pop("own_key_microcredits", UNSET))

        review_cost_funding = cls(
            free_review_microcredits=free_review_microcredits,
            organization_microcredits=organization_microcredits,
            plan_microcredits=plan_microcredits,
            own_key_microcredits=own_key_microcredits,
        )

        review_cost_funding.additional_properties = d
        return review_cost_funding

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
