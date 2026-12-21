from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.llm_provider import LlmProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingModelCheck")


@_attrs_define
class OnboardingModelCheck:
    """The latest stored check.

    Attributes:
        checked_at (datetime.datetime):
        current (bool): Whether the check ran against the binding new reviews use now.
        outcome (Literal['FAILED'] | Literal['UNCHECKED'] | Literal['VALIDATED']):
        provider (LlmProvider):
        cause (None | str | Unset): What failed, or why nothing could be checked; absent when validated.
        model (None | str | Unset):
    """

    checked_at: datetime.datetime
    current: bool
    outcome: Literal["FAILED"] | Literal["UNCHECKED"] | Literal["VALIDATED"]
    provider: LlmProvider
    cause: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checked_at = self.checked_at.isoformat()

        current = self.current

        outcome: Literal["FAILED"] | Literal["UNCHECKED"] | Literal["VALIDATED"]
        outcome = self.outcome

        provider = self.provider.value

        cause: None | str | Unset
        if isinstance(self.cause, Unset):
            cause = UNSET
        else:
            cause = self.cause

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checked_at": checked_at,
                "current": current,
                "outcome": outcome,
                "provider": provider,
            }
        )
        if cause is not UNSET:
            field_dict["cause"] = cause
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        checked_at = datetime.datetime.fromisoformat(d.pop("checked_at"))

        current = d.pop("current")

        def _parse_outcome(
            data: object,
        ) -> Literal["FAILED"] | Literal["UNCHECKED"] | Literal["VALIDATED"]:
            try:
                if not (type(data) is str and data == "VALIDATED"):
                    raise TypeError()
                componentsschemas_model_check_outcome_type_0 = cast(Literal["VALIDATED"], data)
                if componentsschemas_model_check_outcome_type_0 != "VALIDATED":
                    raise ValueError(
                        f"/components/schemas/ModelCheckOutcome_type_0 must match const 'VALIDATED', got '{componentsschemas_model_check_outcome_type_0}'"
                    )
                return componentsschemas_model_check_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "FAILED"):
                    raise TypeError()
                componentsschemas_model_check_outcome_type_1 = cast(Literal["FAILED"], data)
                if componentsschemas_model_check_outcome_type_1 != "FAILED":
                    raise ValueError(
                        f"/components/schemas/ModelCheckOutcome_type_1 must match const 'FAILED', got '{componentsschemas_model_check_outcome_type_1}'"
                    )
                return componentsschemas_model_check_outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNCHECKED"):
                raise TypeError()
            componentsschemas_model_check_outcome_type_2 = cast(Literal["UNCHECKED"], data)
            if componentsschemas_model_check_outcome_type_2 != "UNCHECKED":
                raise ValueError(
                    f"/components/schemas/ModelCheckOutcome_type_2 must match const 'UNCHECKED', got '{componentsschemas_model_check_outcome_type_2}'"
                )
            return componentsschemas_model_check_outcome_type_2

        outcome = _parse_outcome(d.pop("outcome"))

        provider = LlmProvider(d.pop("provider"))

        def _parse_cause(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cause = _parse_cause(d.pop("cause", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        onboarding_model_check = cls(
            checked_at=checked_at,
            current=current,
            outcome=outcome,
            provider=provider,
            cause=cause,
            model=model,
        )

        onboarding_model_check.additional_properties = d
        return onboarding_model_check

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
