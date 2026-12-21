from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.onboarding_rung_state import OnboardingRungState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_attention_repository import OnboardingAttentionRepository


T = TypeVar("T", bound="OnboardingRung")


@_attrs_define
class OnboardingRung:
    """
    Attributes:
        rung (int):
        state (OnboardingRungState):
        step (Literal['cloud_evidence'] | Literal['first_review'] | Literal['settings_file'] | Literal['sign_in'] |
            Literal['slack']):
        attention_repository (None | OnboardingAttentionRepository | Unset): The latest file that needs attention,
            absent once a current file is valid.
    """

    rung: int
    state: OnboardingRungState
    step: (
        Literal["cloud_evidence"]
        | Literal["first_review"]
        | Literal["settings_file"]
        | Literal["sign_in"]
        | Literal["slack"]
    )
    attention_repository: None | OnboardingAttentionRepository | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.onboarding_attention_repository import OnboardingAttentionRepository  # noqa: PLC0415

        rung = self.rung

        state = self.state.value

        step: (
            Literal["cloud_evidence"]
            | Literal["first_review"]
            | Literal["settings_file"]
            | Literal["sign_in"]
            | Literal["slack"]
        )
        step = self.step

        attention_repository: dict[str, Any] | None | Unset
        if isinstance(self.attention_repository, Unset):
            attention_repository = UNSET
        elif isinstance(self.attention_repository, OnboardingAttentionRepository):
            attention_repository = self.attention_repository.to_dict()
        else:
            attention_repository = self.attention_repository

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rung": rung,
                "state": state,
                "step": step,
            }
        )
        if attention_repository is not UNSET:
            field_dict["attention_repository"] = attention_repository

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_attention_repository import OnboardingAttentionRepository  # noqa: PLC0415

        d = dict(src_dict)
        rung = d.pop("rung")

        state = OnboardingRungState(d.pop("state"))

        def _parse_step(
            data: object,
        ) -> (
            Literal["cloud_evidence"]
            | Literal["first_review"]
            | Literal["settings_file"]
            | Literal["sign_in"]
            | Literal["slack"]
        ):
            try:
                if not (type(data) is str and data == "sign_in"):
                    raise TypeError()
                componentsschemas_onboarding_rung_step_type_0 = cast(Literal["sign_in"], data)
                if componentsschemas_onboarding_rung_step_type_0 != "sign_in":
                    raise ValueError(
                        f"/components/schemas/OnboardingRungStep_type_0 must match const 'sign_in', got '{componentsschemas_onboarding_rung_step_type_0}'"
                    )
                return componentsschemas_onboarding_rung_step_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "first_review"):
                    raise TypeError()
                componentsschemas_onboarding_rung_step_type_1 = cast(Literal["first_review"], data)
                if componentsschemas_onboarding_rung_step_type_1 != "first_review":
                    raise ValueError(
                        f"/components/schemas/OnboardingRungStep_type_1 must match const 'first_review', got '{componentsschemas_onboarding_rung_step_type_1}'"
                    )
                return componentsschemas_onboarding_rung_step_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "settings_file"):
                    raise TypeError()
                componentsschemas_onboarding_rung_step_type_2 = cast(Literal["settings_file"], data)
                if componentsschemas_onboarding_rung_step_type_2 != "settings_file":
                    raise ValueError(
                        f"/components/schemas/OnboardingRungStep_type_2 must match const 'settings_file', got '{componentsschemas_onboarding_rung_step_type_2}'"
                    )
                return componentsschemas_onboarding_rung_step_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "slack"):
                    raise TypeError()
                componentsschemas_onboarding_rung_step_type_3 = cast(Literal["slack"], data)
                if componentsschemas_onboarding_rung_step_type_3 != "slack":
                    raise ValueError(
                        f"/components/schemas/OnboardingRungStep_type_3 must match const 'slack', got '{componentsschemas_onboarding_rung_step_type_3}'"
                    )
                return componentsschemas_onboarding_rung_step_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "cloud_evidence"):
                raise TypeError()
            componentsschemas_onboarding_rung_step_type_4 = cast(Literal["cloud_evidence"], data)
            if componentsschemas_onboarding_rung_step_type_4 != "cloud_evidence":
                raise ValueError(
                    f"/components/schemas/OnboardingRungStep_type_4 must match const 'cloud_evidence', got '{componentsschemas_onboarding_rung_step_type_4}'"
                )
            return componentsschemas_onboarding_rung_step_type_4

        step = _parse_step(d.pop("step"))

        def _parse_attention_repository(
            data: object,
        ) -> None | OnboardingAttentionRepository | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                attention_repository_type_0 = OnboardingAttentionRepository.from_dict(data)

                return attention_repository_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingAttentionRepository | Unset, data)

        attention_repository = _parse_attention_repository(d.pop("attention_repository", UNSET))

        onboarding_rung = cls(
            rung=rung,
            state=state,
            step=step,
            attention_repository=attention_repository,
        )

        onboarding_rung.additional_properties = d
        return onboarding_rung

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
