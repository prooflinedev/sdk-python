from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gate_requirement_kind import GateRequirementKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gate_requirement_person import GateRequirementPerson


T = TypeVar("T", bound="GateRequirementPolicy")


@_attrs_define
class GateRequirementPolicy:
    """One kind's current action at a target.

    Attributes:
        action (Literal['ADVISE'] | Literal['HOLD']): What a delivery target's gates do with one kind of confirmed
            requirement. A
             kind no person has set is `Advise`.
        kind (GateRequirementKind): A requirement's form, which its policy is set for.
        set_at (datetime.datetime | None | Unset):
        set_by (GateRequirementPerson | None | Unset): The person who set the action, and when. `None` while the kind
            keeps
             `ADVISE`, which no person set.
    """

    action: Literal["ADVISE"] | Literal["HOLD"]
    kind: GateRequirementKind
    set_at: datetime.datetime | None | Unset = UNSET
    set_by: GateRequirementPerson | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415

        action: Literal["ADVISE"] | Literal["HOLD"]
        action = self.action

        kind = self.kind.value

        set_at: None | str | Unset
        if isinstance(self.set_at, Unset):
            set_at = UNSET
        elif isinstance(self.set_at, datetime.datetime):
            set_at = self.set_at.isoformat()
        else:
            set_at = self.set_at

        set_by: dict[str, Any] | None | Unset
        if isinstance(self.set_by, Unset):
            set_by = UNSET
        elif isinstance(self.set_by, GateRequirementPerson):
            set_by = self.set_by.to_dict()
        else:
            set_by = self.set_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
                "kind": kind,
            }
        )
        if set_at is not UNSET:
            field_dict["set_at"] = set_at
        if set_by is not UNSET:
            field_dict["set_by"] = set_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415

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

        kind = GateRequirementKind(d.pop("kind"))

        def _parse_set_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                set_at_type_0 = datetime.datetime.fromisoformat(data)

                return set_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        set_at = _parse_set_at(d.pop("set_at", UNSET))

        def _parse_set_by(data: object) -> GateRequirementPerson | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                set_by_type_0 = GateRequirementPerson.from_dict(data)

                return set_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateRequirementPerson | None | Unset, data)

        set_by = _parse_set_by(d.pop("set_by", UNSET))

        gate_requirement_policy = cls(
            action=action,
            kind=kind,
            set_at=set_at,
            set_by=set_by,
        )

        gate_requirement_policy.additional_properties = d
        return gate_requirement_policy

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
