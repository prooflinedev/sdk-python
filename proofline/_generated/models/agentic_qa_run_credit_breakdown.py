from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgenticQaRunCreditBreakdown")


@_attrs_define
class AgenticQaRunCreditBreakdown:
    """A run's charge by what it paid for, in microcredits, as
    `billing::breakdown` computes it. The charged categories sum to
    `charged_microcredits`.

       Attributes:
           absorbed_microcredits (int): Cost beyond what the allocation could pay, which Proofline bears and
                never debits. It is not part of `charged_microcredits`.
           adjustment_microcredits (int): Corrected browser receipts: a further charge, or a negative credit
                back.
           browser_microcredits (int):
           compute_microcredits (int):
           held_microcredits (int): What model calls whose outcome is not yet known still hold.
           model_microcredits (int):
           network_microcredits (int):
           unsettled (list[Literal['BROWSER'] | Literal['MODEL']]): While the allocation is `RECONCILING`, the usage whose
               cost is not
                yet known; empty otherwise.
    """

    absorbed_microcredits: int
    adjustment_microcredits: int
    browser_microcredits: int
    compute_microcredits: int
    held_microcredits: int
    model_microcredits: int
    network_microcredits: int
    unsettled: list[Literal["BROWSER"] | Literal["MODEL"]]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        absorbed_microcredits = self.absorbed_microcredits

        adjustment_microcredits = self.adjustment_microcredits

        browser_microcredits = self.browser_microcredits

        compute_microcredits = self.compute_microcredits

        held_microcredits = self.held_microcredits

        model_microcredits = self.model_microcredits

        network_microcredits = self.network_microcredits

        unsettled = []
        for unsettled_item_data in self.unsettled:
            unsettled_item: Literal["BROWSER"] | Literal["MODEL"]
            unsettled_item = unsettled_item_data
            unsettled.append(unsettled_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "absorbed_microcredits": absorbed_microcredits,
                "adjustment_microcredits": adjustment_microcredits,
                "browser_microcredits": browser_microcredits,
                "compute_microcredits": compute_microcredits,
                "held_microcredits": held_microcredits,
                "model_microcredits": model_microcredits,
                "network_microcredits": network_microcredits,
                "unsettled": unsettled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        absorbed_microcredits = d.pop("absorbed_microcredits")

        adjustment_microcredits = d.pop("adjustment_microcredits")

        browser_microcredits = d.pop("browser_microcredits")

        compute_microcredits = d.pop("compute_microcredits")

        held_microcredits = d.pop("held_microcredits")

        model_microcredits = d.pop("model_microcredits")

        network_microcredits = d.pop("network_microcredits")

        unsettled = []
        _unsettled = d.pop("unsettled")
        for unsettled_item_data in _unsettled:

            def _parse_unsettled_item(data: object) -> Literal["BROWSER"] | Literal["MODEL"]:
                try:
                    if not (type(data) is str and data == "BROWSER"):
                        raise TypeError()
                    componentsschemas_agentic_qa_run_unsettled_usage_type_0 = cast(
                        Literal["BROWSER"], data
                    )
                    if componentsschemas_agentic_qa_run_unsettled_usage_type_0 != "BROWSER":
                        raise ValueError(
                            f"/components/schemas/AgenticQaRunUnsettledUsage_type_0 must match const 'BROWSER', got '{componentsschemas_agentic_qa_run_unsettled_usage_type_0}'"
                        )
                    return componentsschemas_agentic_qa_run_unsettled_usage_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not (type(data) is str and data == "MODEL"):
                    raise TypeError()
                componentsschemas_agentic_qa_run_unsettled_usage_type_1 = cast(
                    Literal["MODEL"], data
                )
                if componentsschemas_agentic_qa_run_unsettled_usage_type_1 != "MODEL":
                    raise ValueError(
                        f"/components/schemas/AgenticQaRunUnsettledUsage_type_1 must match const 'MODEL', got '{componentsschemas_agentic_qa_run_unsettled_usage_type_1}'"
                    )
                return componentsschemas_agentic_qa_run_unsettled_usage_type_1

            unsettled_item = _parse_unsettled_item(unsettled_item_data)

            unsettled.append(unsettled_item)

        agentic_qa_run_credit_breakdown = cls(
            absorbed_microcredits=absorbed_microcredits,
            adjustment_microcredits=adjustment_microcredits,
            browser_microcredits=browser_microcredits,
            compute_microcredits=compute_microcredits,
            held_microcredits=held_microcredits,
            model_microcredits=model_microcredits,
            network_microcredits=network_microcredits,
            unsettled=unsettled,
        )

        agentic_qa_run_credit_breakdown.additional_properties = d
        return agentic_qa_run_credit_breakdown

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
