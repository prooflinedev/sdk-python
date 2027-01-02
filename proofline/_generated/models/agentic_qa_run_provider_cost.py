from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agentic_qa_run_provider_cost_state_type_0 import AgenticQaRunProviderCostStateType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgenticQaRunProviderCost")


@_attrs_define
class AgenticQaRunProviderCost:
    """What Compute Engine billed for a desktop run's VM and its boot disk, read
    once from the Cloud Billing export after the VM was deleted (see
    "Provider cost"). Amounts are millionths of `currency`.

       Attributes:
           state (AgenticQaRunProviderCostStateType0 | Literal['PENDING']): Whether a desktop run's provider cost is known.
           boot_disk_micros (int | None | Unset): The boot disk's cost before the provider's credits. Absent while
                pending.
           credit_micros (int | None | Unset): The provider's credits on those costs, such as sustained-use
                discounts, negative when they reduce them. Absent while pending.
           currency (None | str | Unset): The billing account's ISO 4217 code. Absent while pending, and when
                the provider never created the VM.
           instance_micros (int | None | Unset): The VM's cost before the provider's credits. Absent while pending.
    """

    state: AgenticQaRunProviderCostStateType0 | Literal["PENDING"]
    boot_disk_micros: int | None | Unset = UNSET
    credit_micros: int | None | Unset = UNSET
    currency: None | str | Unset = UNSET
    instance_micros: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: Literal["PENDING"] | str
        if isinstance(self.state, AgenticQaRunProviderCostStateType0):
            state = self.state.value
        else:
            state = self.state

        boot_disk_micros: int | None | Unset
        if isinstance(self.boot_disk_micros, Unset):
            boot_disk_micros = UNSET
        else:
            boot_disk_micros = self.boot_disk_micros

        credit_micros: int | None | Unset
        if isinstance(self.credit_micros, Unset):
            credit_micros = UNSET
        else:
            credit_micros = self.credit_micros

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        instance_micros: int | None | Unset
        if isinstance(self.instance_micros, Unset):
            instance_micros = UNSET
        else:
            instance_micros = self.instance_micros

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if boot_disk_micros is not UNSET:
            field_dict["boot_disk_micros"] = boot_disk_micros
        if credit_micros is not UNSET:
            field_dict["credit_micros"] = credit_micros
        if currency is not UNSET:
            field_dict["currency"] = currency
        if instance_micros is not UNSET:
            field_dict["instance_micros"] = instance_micros

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_state(data: object) -> AgenticQaRunProviderCostStateType0 | Literal["PENDING"]:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_agentic_qa_run_provider_cost_state_type_0 = (
                    AgenticQaRunProviderCostStateType0(data)
                )

                return componentsschemas_agentic_qa_run_provider_cost_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "PENDING"):
                raise TypeError()
            componentsschemas_agentic_qa_run_provider_cost_state_type_1 = cast(
                Literal["PENDING"], data
            )
            if componentsschemas_agentic_qa_run_provider_cost_state_type_1 != "PENDING":
                raise ValueError(
                    f"/components/schemas/AgenticQaRunProviderCostState_type_1 must match const 'PENDING', got '{componentsschemas_agentic_qa_run_provider_cost_state_type_1}'"
                )
            return componentsschemas_agentic_qa_run_provider_cost_state_type_1

        state = _parse_state(d.pop("state"))

        def _parse_boot_disk_micros(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        boot_disk_micros = _parse_boot_disk_micros(d.pop("boot_disk_micros", UNSET))

        def _parse_credit_micros(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        credit_micros = _parse_credit_micros(d.pop("credit_micros", UNSET))

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_instance_micros(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        instance_micros = _parse_instance_micros(d.pop("instance_micros", UNSET))

        agentic_qa_run_provider_cost = cls(
            state=state,
            boot_disk_micros=boot_disk_micros,
            credit_micros=credit_micros,
            currency=currency,
            instance_micros=instance_micros,
        )

        agentic_qa_run_provider_cost.additional_properties = d
        return agentic_qa_run_provider_cost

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
