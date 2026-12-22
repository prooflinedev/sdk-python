from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.llm_provider import LlmProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="HostedModelChoice")


@_attrs_define
class HostedModelChoice:
    """One explicit Proofline-hosted model evaluated server-side for an organization.

    Attributes:
        eligible (bool): Whether an administrator may save and run this hosted choice now.
        label (str): Human-readable display label.
        model (str): Exact model identifier saved under `provider: "DEPLOYMENT"`.
        supports_reasoning_effort (bool): Whether this model accepts an OpenAI reasoning effort.
        vendor (LlmProvider):
        unavailable_code (Literal['IN_ACCOUNT_BILLING'] | Literal['NOT_DEPLOYED'] | Literal['PRICING_UNAVAILABLE'] |
            Literal['PROVIDER_NOT_ALLOWED'] | Literal['ZERO_RETENTION_UNATTESTED'] | None | Unset): Stable reason code when
            `eligible` is `false`.
        unavailable_reason (None | str | Unset): Reader-facing explanation when `eligible` is `false`.
    """

    eligible: bool
    label: str
    model: str
    supports_reasoning_effort: bool
    vendor: LlmProvider
    unavailable_code: (
        Literal["IN_ACCOUNT_BILLING"]
        | Literal["NOT_DEPLOYED"]
        | Literal["PRICING_UNAVAILABLE"]
        | Literal["PROVIDER_NOT_ALLOWED"]
        | Literal["ZERO_RETENTION_UNATTESTED"]
        | None
        | Unset
    ) = UNSET
    unavailable_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        eligible = self.eligible

        label = self.label

        model = self.model

        supports_reasoning_effort = self.supports_reasoning_effort

        vendor = self.vendor.value

        unavailable_code: (
            Literal["IN_ACCOUNT_BILLING"]
            | Literal["NOT_DEPLOYED"]
            | Literal["PRICING_UNAVAILABLE"]
            | Literal["PROVIDER_NOT_ALLOWED"]
            | Literal["ZERO_RETENTION_UNATTESTED"]
            | None
            | Unset
        )
        if isinstance(self.unavailable_code, Unset):
            unavailable_code = UNSET
        else:
            unavailable_code = self.unavailable_code

        unavailable_reason: None | str | Unset
        if isinstance(self.unavailable_reason, Unset):
            unavailable_reason = UNSET
        else:
            unavailable_reason = self.unavailable_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "eligible": eligible,
                "label": label,
                "model": model,
                "supports_reasoning_effort": supports_reasoning_effort,
                "vendor": vendor,
            }
        )
        if unavailable_code is not UNSET:
            field_dict["unavailable_code"] = unavailable_code
        if unavailable_reason is not UNSET:
            field_dict["unavailable_reason"] = unavailable_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        eligible = d.pop("eligible")

        label = d.pop("label")

        model = d.pop("model")

        supports_reasoning_effort = d.pop("supports_reasoning_effort")

        vendor = LlmProvider(d.pop("vendor"))

        def _parse_unavailable_code(
            data: object,
        ) -> (
            Literal["IN_ACCOUNT_BILLING"]
            | Literal["NOT_DEPLOYED"]
            | Literal["PRICING_UNAVAILABLE"]
            | Literal["PROVIDER_NOT_ALLOWED"]
            | Literal["ZERO_RETENTION_UNATTESTED"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "NOT_DEPLOYED"):
                    raise TypeError()
                componentsschemas_hosted_model_unavailable_reason_type_0 = cast(
                    Literal["NOT_DEPLOYED"], data
                )
                if componentsschemas_hosted_model_unavailable_reason_type_0 != "NOT_DEPLOYED":
                    raise ValueError(
                        f"/components/schemas/HostedModelUnavailableReason_type_0 must match const 'NOT_DEPLOYED', got '{componentsschemas_hosted_model_unavailable_reason_type_0}'"
                    )
                return componentsschemas_hosted_model_unavailable_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PROVIDER_NOT_ALLOWED"):
                    raise TypeError()
                componentsschemas_hosted_model_unavailable_reason_type_1 = cast(
                    Literal["PROVIDER_NOT_ALLOWED"], data
                )
                if (
                    componentsschemas_hosted_model_unavailable_reason_type_1
                    != "PROVIDER_NOT_ALLOWED"
                ):
                    raise ValueError(
                        f"/components/schemas/HostedModelUnavailableReason_type_1 must match const 'PROVIDER_NOT_ALLOWED', got '{componentsschemas_hosted_model_unavailable_reason_type_1}'"
                    )
                return componentsschemas_hosted_model_unavailable_reason_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ZERO_RETENTION_UNATTESTED"):
                    raise TypeError()
                componentsschemas_hosted_model_unavailable_reason_type_2 = cast(
                    Literal["ZERO_RETENTION_UNATTESTED"], data
                )
                if (
                    componentsschemas_hosted_model_unavailable_reason_type_2
                    != "ZERO_RETENTION_UNATTESTED"
                ):
                    raise ValueError(
                        f"/components/schemas/HostedModelUnavailableReason_type_2 must match const 'ZERO_RETENTION_UNATTESTED', got '{componentsschemas_hosted_model_unavailable_reason_type_2}'"
                    )
                return componentsschemas_hosted_model_unavailable_reason_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PRICING_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_hosted_model_unavailable_reason_type_3 = cast(
                    Literal["PRICING_UNAVAILABLE"], data
                )
                if (
                    componentsschemas_hosted_model_unavailable_reason_type_3
                    != "PRICING_UNAVAILABLE"
                ):
                    raise ValueError(
                        f"/components/schemas/HostedModelUnavailableReason_type_3 must match const 'PRICING_UNAVAILABLE', got '{componentsschemas_hosted_model_unavailable_reason_type_3}'"
                    )
                return componentsschemas_hosted_model_unavailable_reason_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "IN_ACCOUNT_BILLING"):
                    raise TypeError()
                componentsschemas_hosted_model_unavailable_reason_type_4 = cast(
                    Literal["IN_ACCOUNT_BILLING"], data
                )
                if componentsschemas_hosted_model_unavailable_reason_type_4 != "IN_ACCOUNT_BILLING":
                    raise ValueError(
                        f"/components/schemas/HostedModelUnavailableReason_type_4 must match const 'IN_ACCOUNT_BILLING', got '{componentsschemas_hosted_model_unavailable_reason_type_4}'"
                    )
                return componentsschemas_hosted_model_unavailable_reason_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["IN_ACCOUNT_BILLING"]
                | Literal["NOT_DEPLOYED"]
                | Literal["PRICING_UNAVAILABLE"]
                | Literal["PROVIDER_NOT_ALLOWED"]
                | Literal["ZERO_RETENTION_UNATTESTED"]
                | None
                | Unset,
                data,
            )

        unavailable_code = _parse_unavailable_code(d.pop("unavailable_code", UNSET))

        def _parse_unavailable_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unavailable_reason = _parse_unavailable_reason(d.pop("unavailable_reason", UNSET))

        hosted_model_choice = cls(
            eligible=eligible,
            label=label,
            model=model,
            supports_reasoning_effort=supports_reasoning_effort,
            vendor=vendor,
            unavailable_code=unavailable_code,
            unavailable_reason=unavailable_reason,
        )

        hosted_model_choice.additional_properties = d
        return hosted_model_choice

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
