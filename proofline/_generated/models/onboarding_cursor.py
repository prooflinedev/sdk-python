from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.onboarding_environment_step_type_0 import OnboardingEnvironmentStepType0
from ..models.onboarding_stage import OnboardingStage
from ..types import UNSET, Unset

T = TypeVar("T", bound="OnboardingCursor")


@_attrs_define
class OnboardingCursor:
    """One person's position in setup.

    `active_repository_id` and `active_draft_id` are stored as written and
    resolved against the organization's document on every read. An id the
    document no longer holds reads as absent, which moves the reader one step
    up: to the environment list of the repository when its draft is gone, and
    to the setup summary when the repository itself is gone. A raw id is never
    served for something that cannot be named.

       Attributes:
           active_draft_id (None | Unset | UUID):
           active_repository_id (None | Unset | UUID):
           environment_step (Literal['CONFIRM'] | OnboardingEnvironmentStepType0 | Unset):  Default:
               OnboardingEnvironmentStepType0.CHECKS.
           stage (OnboardingStage | Unset): The questions setup asks, in the order it asks them.

                `DEVELOPERS` asks who Proofline reviews. It follows the
                environments, so the seats are assigned while the first syncs run, and it
                precedes the finish. Default: OnboardingStage.GITHUB.
    """

    active_draft_id: None | Unset | UUID = UNSET
    active_repository_id: None | Unset | UUID = UNSET
    environment_step: Literal["CONFIRM"] | OnboardingEnvironmentStepType0 | Unset = (
        OnboardingEnvironmentStepType0.CHECKS
    )
    stage: OnboardingStage | Unset = OnboardingStage.GITHUB

    def to_dict(self) -> dict[str, Any]:
        active_draft_id: None | str | Unset
        if isinstance(self.active_draft_id, Unset):
            active_draft_id = UNSET
        elif isinstance(self.active_draft_id, UUID):
            active_draft_id = str(self.active_draft_id)
        else:
            active_draft_id = self.active_draft_id

        active_repository_id: None | str | Unset
        if isinstance(self.active_repository_id, Unset):
            active_repository_id = UNSET
        elif isinstance(self.active_repository_id, UUID):
            active_repository_id = str(self.active_repository_id)
        else:
            active_repository_id = self.active_repository_id

        environment_step: Literal["CONFIRM"] | str | Unset
        if isinstance(self.environment_step, Unset):
            environment_step = UNSET
        elif isinstance(self.environment_step, OnboardingEnvironmentStepType0):
            environment_step = self.environment_step.value
        else:
            environment_step = self.environment_step

        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if active_draft_id is not UNSET:
            field_dict["active_draft_id"] = active_draft_id
        if active_repository_id is not UNSET:
            field_dict["active_repository_id"] = active_repository_id
        if environment_step is not UNSET:
            field_dict["environment_step"] = environment_step
        if stage is not UNSET:
            field_dict["stage"] = stage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_active_draft_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                active_draft_id_type_0 = UUID(data)

                return active_draft_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        active_draft_id = _parse_active_draft_id(d.pop("active_draft_id", UNSET))

        def _parse_active_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                active_repository_id_type_0 = UUID(data)

                return active_repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        active_repository_id = _parse_active_repository_id(d.pop("active_repository_id", UNSET))

        def _parse_environment_step(
            data: object,
        ) -> Literal["CONFIRM"] | OnboardingEnvironmentStepType0 | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_onboarding_environment_step_type_0 = (
                    OnboardingEnvironmentStepType0(data)
                )

                return componentsschemas_onboarding_environment_step_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "CONFIRM"):
                raise TypeError()
            componentsschemas_onboarding_environment_step_type_1 = cast(Literal["CONFIRM"], data)
            if componentsschemas_onboarding_environment_step_type_1 != "CONFIRM":
                raise ValueError(
                    f"/components/schemas/OnboardingEnvironmentStep_type_1 must match const 'CONFIRM', got '{componentsschemas_onboarding_environment_step_type_1}'"
                )
            return componentsschemas_onboarding_environment_step_type_1

        environment_step = _parse_environment_step(d.pop("environment_step", UNSET))

        _stage = d.pop("stage", UNSET)
        stage: OnboardingStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = OnboardingStage(_stage)

        onboarding_cursor = cls(
            active_draft_id=active_draft_id,
            active_repository_id=active_repository_id,
            environment_step=environment_step,
            stage=stage,
        )

        return onboarding_cursor
