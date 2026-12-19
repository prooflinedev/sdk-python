from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetGateRequirementPolicy")


@_attrs_define
class SetGateRequirementPolicy:
    """A kind's new action.

    Attributes:
        action (Literal['ADVISE'] | Literal['HOLD']): What a delivery target's gates do with one kind of confirmed
            requirement. A
             kind no person has set is `Advise`.
    """

    action: Literal["ADVISE"] | Literal["HOLD"]

    def to_dict(self) -> dict[str, Any]:
        action: Literal["ADVISE"] | Literal["HOLD"]
        action = self.action

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_action(data: object) -> Literal["ADVISE"] | Literal["HOLD"]:
            try:
                if not (type(data) is str and data == "ADVISE"):
                    raise TypeError()
                componentsschemas_gate_requirement_policy_action_type_0 = cast(
                    Literal["ADVISE"], data
                )
                if componentsschemas_gate_requirement_policy_action_type_0 != "ADVISE":
                    raise ValueError(
                        f"/components/schemas/GateRequirementPolicyAction_type_0 must match const 'ADVISE', got '{componentsschemas_gate_requirement_policy_action_type_0}'"
                    )
                return componentsschemas_gate_requirement_policy_action_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "HOLD"):
                raise TypeError()
            componentsschemas_gate_requirement_policy_action_type_1 = cast(Literal["HOLD"], data)
            if componentsschemas_gate_requirement_policy_action_type_1 != "HOLD":
                raise ValueError(
                    f"/components/schemas/GateRequirementPolicyAction_type_1 must match const 'HOLD', got '{componentsschemas_gate_requirement_policy_action_type_1}'"
                )
            return componentsschemas_gate_requirement_policy_action_type_1

        action = _parse_action(d.pop("action"))

        set_gate_requirement_policy = cls(
            action=action,
        )

        return set_gate_requirement_policy
