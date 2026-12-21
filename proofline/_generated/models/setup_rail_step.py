from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_rail_step_kind import SetupRailStepKind
from ..models.setup_rail_step_state_type_0 import SetupRailStepStateType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupRailStep")


@_attrs_define
class SetupRailStep:
    """
    Attributes:
        optional (bool): Whether setup can finish without this step.
        state (Literal['NOT_APPLICABLE'] | Literal['SKIPPED'] | Literal['WAITING'] | Literal['YOURS'] |
            SetupRailStepStateType0):
        step (SetupRailStepKind):
        reason (None | str | Unset): A server-written sentence for a `WAITING` or `NOT_APPLICABLE` step.
        waiting_on (None | str | Unset): Who the step waits on, in plain words; present only while `WAITING`.
    """

    optional: bool
    state: (
        Literal["NOT_APPLICABLE"]
        | Literal["SKIPPED"]
        | Literal["WAITING"]
        | Literal["YOURS"]
        | SetupRailStepStateType0
    )
    step: SetupRailStepKind
    reason: None | str | Unset = UNSET
    waiting_on: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        optional = self.optional

        state: (
            Literal["NOT_APPLICABLE"]
            | Literal["SKIPPED"]
            | Literal["WAITING"]
            | Literal["YOURS"]
            | str
        )
        if isinstance(self.state, SetupRailStepStateType0):
            state = self.state.value
        else:
            state = self.state

        step = self.step.value

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        waiting_on: None | str | Unset
        if isinstance(self.waiting_on, Unset):
            waiting_on = UNSET
        else:
            waiting_on = self.waiting_on

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "optional": optional,
                "state": state,
                "step": step,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if waiting_on is not UNSET:
            field_dict["waiting_on"] = waiting_on

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        optional = d.pop("optional")

        def _parse_state(
            data: object,
        ) -> (
            Literal["NOT_APPLICABLE"]
            | Literal["SKIPPED"]
            | Literal["WAITING"]
            | Literal["YOURS"]
            | SetupRailStepStateType0
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_setup_rail_step_state_type_0 = SetupRailStepStateType0(data)

                return componentsschemas_setup_rail_step_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SKIPPED"):
                    raise TypeError()
                componentsschemas_setup_rail_step_state_type_1 = cast(Literal["SKIPPED"], data)
                if componentsschemas_setup_rail_step_state_type_1 != "SKIPPED":
                    raise ValueError(
                        f"/components/schemas/SetupRailStepState_type_1 must match const 'SKIPPED', got '{componentsschemas_setup_rail_step_state_type_1}'"
                    )
                return componentsschemas_setup_rail_step_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "YOURS"):
                    raise TypeError()
                componentsschemas_setup_rail_step_state_type_2 = cast(Literal["YOURS"], data)
                if componentsschemas_setup_rail_step_state_type_2 != "YOURS":
                    raise ValueError(
                        f"/components/schemas/SetupRailStepState_type_2 must match const 'YOURS', got '{componentsschemas_setup_rail_step_state_type_2}'"
                    )
                return componentsschemas_setup_rail_step_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "WAITING"):
                    raise TypeError()
                componentsschemas_setup_rail_step_state_type_3 = cast(Literal["WAITING"], data)
                if componentsschemas_setup_rail_step_state_type_3 != "WAITING":
                    raise ValueError(
                        f"/components/schemas/SetupRailStepState_type_3 must match const 'WAITING', got '{componentsschemas_setup_rail_step_state_type_3}'"
                    )
                return componentsschemas_setup_rail_step_state_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "NOT_APPLICABLE"):
                raise TypeError()
            componentsschemas_setup_rail_step_state_type_4 = cast(Literal["NOT_APPLICABLE"], data)
            if componentsschemas_setup_rail_step_state_type_4 != "NOT_APPLICABLE":
                raise ValueError(
                    f"/components/schemas/SetupRailStepState_type_4 must match const 'NOT_APPLICABLE', got '{componentsschemas_setup_rail_step_state_type_4}'"
                )
            return componentsschemas_setup_rail_step_state_type_4

        state = _parse_state(d.pop("state"))

        step = SetupRailStepKind(d.pop("step"))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_waiting_on(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        waiting_on = _parse_waiting_on(d.pop("waiting_on", UNSET))

        setup_rail_step = cls(
            optional=optional,
            state=state,
            step=step,
            reason=reason,
            waiting_on=waiting_on,
        )

        setup_rail_step.additional_properties = d
        return setup_rail_step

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
