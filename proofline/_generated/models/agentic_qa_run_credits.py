from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agentic_qa_run_credit_breakdown import AgenticQaRunCreditBreakdown
    from ..models.agentic_qa_run_provider_cost import AgenticQaRunProviderCost


T = TypeVar("T", bound="AgenticQaRunCredits")


@_attrs_define
class AgenticQaRunCredits:
    """What a run's allocation holds and has charged, in microcredits.

    Attributes:
        allocated_microcredits (int):
        charged_microcredits (int):
        state (str): `HELD`, `SETTLED` or `RECONCILING` (see "Credits").
        breakdown (AgenticQaRunCreditBreakdown | None | Unset): What the charge is made of. The read of one run includes
            it; a
             setup's history does not.
        provider_cost (AgenticQaRunProviderCost | None | Unset): What the provider billed for a desktop run's VM, to
            compare with
             the credits. The read of one desktop run includes it.
    """

    allocated_microcredits: int
    charged_microcredits: int
    state: str
    breakdown: AgenticQaRunCreditBreakdown | None | Unset = UNSET
    provider_cost: AgenticQaRunProviderCost | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agentic_qa_run_credit_breakdown import AgenticQaRunCreditBreakdown  # noqa: PLC0415
        from ..models.agentic_qa_run_provider_cost import AgenticQaRunProviderCost  # noqa: PLC0415

        allocated_microcredits = self.allocated_microcredits

        charged_microcredits = self.charged_microcredits

        state = self.state

        breakdown: dict[str, Any] | None | Unset
        if isinstance(self.breakdown, Unset):
            breakdown = UNSET
        elif isinstance(self.breakdown, AgenticQaRunCreditBreakdown):
            breakdown = self.breakdown.to_dict()
        else:
            breakdown = self.breakdown

        provider_cost: dict[str, Any] | None | Unset
        if isinstance(self.provider_cost, Unset):
            provider_cost = UNSET
        elif isinstance(self.provider_cost, AgenticQaRunProviderCost):
            provider_cost = self.provider_cost.to_dict()
        else:
            provider_cost = self.provider_cost

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allocated_microcredits": allocated_microcredits,
                "charged_microcredits": charged_microcredits,
                "state": state,
            }
        )
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if provider_cost is not UNSET:
            field_dict["provider_cost"] = provider_cost

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agentic_qa_run_credit_breakdown import AgenticQaRunCreditBreakdown  # noqa: PLC0415
        from ..models.agentic_qa_run_provider_cost import AgenticQaRunProviderCost  # noqa: PLC0415

        d = dict(src_dict)
        allocated_microcredits = d.pop("allocated_microcredits")

        charged_microcredits = d.pop("charged_microcredits")

        state = d.pop("state")

        def _parse_breakdown(data: object) -> AgenticQaRunCreditBreakdown | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                breakdown_type_0 = AgenticQaRunCreditBreakdown.from_dict(data)

                return breakdown_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgenticQaRunCreditBreakdown | None | Unset, data)

        breakdown = _parse_breakdown(d.pop("breakdown", UNSET))

        def _parse_provider_cost(data: object) -> AgenticQaRunProviderCost | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                provider_cost_type_0 = AgenticQaRunProviderCost.from_dict(data)

                return provider_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgenticQaRunProviderCost | None | Unset, data)

        provider_cost = _parse_provider_cost(d.pop("provider_cost", UNSET))

        agentic_qa_run_credits = cls(
            allocated_microcredits=allocated_microcredits,
            charged_microcredits=charged_microcredits,
            state=state,
            breakdown=breakdown,
            provider_cost=provider_cost,
        )

        agentic_qa_run_credits.additional_properties = d
        return agentic_qa_run_credits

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
