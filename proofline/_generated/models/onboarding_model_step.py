from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.llm_provider import LlmProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_model_check import OnboardingModelCheck


T = TypeVar("T", bound="OnboardingModelStep")


@_attrs_define
class OnboardingModelStep:
    """
    Attributes:
        proofline_models_available (bool): Whether Proofline's own models can review this organization's code.
             The console offers them, selected, only when this is true.
        provider (LlmProvider):
        standard (bool): Whether a review started on Proofline's own models is what answered
             the step, with no provider of the organization's own chosen.
        state (Literal['ANSWERED'] | Literal['OPEN'] | Literal['SKIPPED'] | Literal['VALIDATED']):
        latest_check (None | OnboardingModelCheck | Unset):
        model (None | str | Unset): The model new reviews would use now, when the binding resolves.
        skipped_at (datetime.datetime | None | Unset):
        unavailable_cause (None | str | Unset): Why new reviews would run without a model, when the binding does not
             resolve. A review started now checks fixed rules only.
    """

    proofline_models_available: bool
    provider: LlmProvider
    standard: bool
    state: Literal["ANSWERED"] | Literal["OPEN"] | Literal["SKIPPED"] | Literal["VALIDATED"]
    latest_check: None | OnboardingModelCheck | Unset = UNSET
    model: None | str | Unset = UNSET
    skipped_at: datetime.datetime | None | Unset = UNSET
    unavailable_cause: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.onboarding_model_check import OnboardingModelCheck  # noqa: PLC0415

        proofline_models_available = self.proofline_models_available

        provider = self.provider.value

        standard = self.standard

        state: Literal["ANSWERED"] | Literal["OPEN"] | Literal["SKIPPED"] | Literal["VALIDATED"]
        state = self.state

        latest_check: dict[str, Any] | None | Unset
        if isinstance(self.latest_check, Unset):
            latest_check = UNSET
        elif isinstance(self.latest_check, OnboardingModelCheck):
            latest_check = self.latest_check.to_dict()
        else:
            latest_check = self.latest_check

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        skipped_at: None | str | Unset
        if isinstance(self.skipped_at, Unset):
            skipped_at = UNSET
        elif isinstance(self.skipped_at, datetime.datetime):
            skipped_at = self.skipped_at.isoformat()
        else:
            skipped_at = self.skipped_at

        unavailable_cause: None | str | Unset
        if isinstance(self.unavailable_cause, Unset):
            unavailable_cause = UNSET
        else:
            unavailable_cause = self.unavailable_cause

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "proofline_models_available": proofline_models_available,
                "provider": provider,
                "standard": standard,
                "state": state,
            }
        )
        if latest_check is not UNSET:
            field_dict["latest_check"] = latest_check
        if model is not UNSET:
            field_dict["model"] = model
        if skipped_at is not UNSET:
            field_dict["skipped_at"] = skipped_at
        if unavailable_cause is not UNSET:
            field_dict["unavailable_cause"] = unavailable_cause

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_model_check import OnboardingModelCheck  # noqa: PLC0415

        d = dict(src_dict)
        proofline_models_available = d.pop("proofline_models_available")

        provider = LlmProvider(d.pop("provider"))

        standard = d.pop("standard")

        def _parse_state(
            data: object,
        ) -> Literal["ANSWERED"] | Literal["OPEN"] | Literal["SKIPPED"] | Literal["VALIDATED"]:
            try:
                if not (type(data) is str and data == "VALIDATED"):
                    raise TypeError()
                componentsschemas_onboarding_model_step_state_type_0 = cast(
                    Literal["VALIDATED"], data
                )
                if componentsschemas_onboarding_model_step_state_type_0 != "VALIDATED":
                    raise ValueError(
                        f"/components/schemas/OnboardingModelStepState_type_0 must match const 'VALIDATED', got '{componentsschemas_onboarding_model_step_state_type_0}'"
                    )
                return componentsschemas_onboarding_model_step_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SKIPPED"):
                    raise TypeError()
                componentsschemas_onboarding_model_step_state_type_1 = cast(
                    Literal["SKIPPED"], data
                )
                if componentsschemas_onboarding_model_step_state_type_1 != "SKIPPED":
                    raise ValueError(
                        f"/components/schemas/OnboardingModelStepState_type_1 must match const 'SKIPPED', got '{componentsschemas_onboarding_model_step_state_type_1}'"
                    )
                return componentsschemas_onboarding_model_step_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ANSWERED"):
                    raise TypeError()
                componentsschemas_onboarding_model_step_state_type_2 = cast(
                    Literal["ANSWERED"], data
                )
                if componentsschemas_onboarding_model_step_state_type_2 != "ANSWERED":
                    raise ValueError(
                        f"/components/schemas/OnboardingModelStepState_type_2 must match const 'ANSWERED', got '{componentsschemas_onboarding_model_step_state_type_2}'"
                    )
                return componentsschemas_onboarding_model_step_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "OPEN"):
                raise TypeError()
            componentsschemas_onboarding_model_step_state_type_3 = cast(Literal["OPEN"], data)
            if componentsschemas_onboarding_model_step_state_type_3 != "OPEN":
                raise ValueError(
                    f"/components/schemas/OnboardingModelStepState_type_3 must match const 'OPEN', got '{componentsschemas_onboarding_model_step_state_type_3}'"
                )
            return componentsschemas_onboarding_model_step_state_type_3

        state = _parse_state(d.pop("state"))

        def _parse_latest_check(data: object) -> None | OnboardingModelCheck | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_check_type_0 = OnboardingModelCheck.from_dict(data)

                return latest_check_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingModelCheck | Unset, data)

        latest_check = _parse_latest_check(d.pop("latest_check", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_skipped_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                skipped_at_type_0 = datetime.datetime.fromisoformat(data)

                return skipped_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        skipped_at = _parse_skipped_at(d.pop("skipped_at", UNSET))

        def _parse_unavailable_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unavailable_cause = _parse_unavailable_cause(d.pop("unavailable_cause", UNSET))

        onboarding_model_step = cls(
            proofline_models_available=proofline_models_available,
            provider=provider,
            standard=standard,
            state=state,
            latest_check=latest_check,
            model=model,
            skipped_at=skipped_at,
            unavailable_cause=unavailable_cause,
        )

        onboarding_model_step.additional_properties = d
        return onboarding_model_step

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
