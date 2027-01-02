from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_step_name import SetupStepName
from ..models.setup_step_state import SetupStepState
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupStep")


@_attrs_define
class SetupStep:
    """
    Attributes:
        state (SetupStepState):
        step (SetupStepName):
        actor (Literal['agent'] | Literal['person'] | Literal['proofline'] | None | Unset): Who acts next.
        expected_by (datetime.datetime | None | Unset): When a running step should finish.
        fix (None | str | Unset):
        late (bool | Unset): A running step has taken twice its expected time.
        person_role (None | str | Unset): The kind of administrator, when a person acts.
        reason (None | str | Unset):
        resource_types (list[str] | Unset): Resource types this step could not read, or read only in part.
        sentence (None | str | Unset):
        since (datetime.datetime | None | Unset):
    """

    state: SetupStepState
    step: SetupStepName
    actor: Literal["agent"] | Literal["person"] | Literal["proofline"] | None | Unset = UNSET
    expected_by: datetime.datetime | None | Unset = UNSET
    fix: None | str | Unset = UNSET
    late: bool | Unset = UNSET
    person_role: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    resource_types: list[str] | Unset = UNSET
    sentence: None | str | Unset = UNSET
    since: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        step = self.step.value

        actor: Literal["agent"] | Literal["person"] | Literal["proofline"] | None | Unset
        if isinstance(self.actor, Unset):
            actor = UNSET
        else:
            actor = self.actor

        expected_by: None | str | Unset
        if isinstance(self.expected_by, Unset):
            expected_by = UNSET
        elif isinstance(self.expected_by, datetime.datetime):
            expected_by = self.expected_by.isoformat()
        else:
            expected_by = self.expected_by

        fix: None | str | Unset
        if isinstance(self.fix, Unset):
            fix = UNSET
        else:
            fix = self.fix

        late = self.late

        person_role: None | str | Unset
        if isinstance(self.person_role, Unset):
            person_role = UNSET
        else:
            person_role = self.person_role

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        resource_types: list[str] | Unset = UNSET
        if not isinstance(self.resource_types, Unset):
            resource_types = self.resource_types

        sentence: None | str | Unset
        if isinstance(self.sentence, Unset):
            sentence = UNSET
        else:
            sentence = self.sentence

        since: None | str | Unset
        if isinstance(self.since, Unset):
            since = UNSET
        elif isinstance(self.since, datetime.datetime):
            since = self.since.isoformat()
        else:
            since = self.since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
                "step": step,
            }
        )
        if actor is not UNSET:
            field_dict["actor"] = actor
        if expected_by is not UNSET:
            field_dict["expected_by"] = expected_by
        if fix is not UNSET:
            field_dict["fix"] = fix
        if late is not UNSET:
            field_dict["late"] = late
        if person_role is not UNSET:
            field_dict["person_role"] = person_role
        if reason is not UNSET:
            field_dict["reason"] = reason
        if resource_types is not UNSET:
            field_dict["resource_types"] = resource_types
        if sentence is not UNSET:
            field_dict["sentence"] = sentence
        if since is not UNSET:
            field_dict["since"] = since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = SetupStepState(d.pop("state"))

        step = SetupStepName(d.pop("step"))

        def _parse_actor(
            data: object,
        ) -> Literal["agent"] | Literal["person"] | Literal["proofline"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "agent"):
                    raise TypeError()
                componentsschemas_diagnosis_actor_type_0 = cast(Literal["agent"], data)
                if componentsschemas_diagnosis_actor_type_0 != "agent":
                    raise ValueError(
                        f"/components/schemas/DiagnosisActor_type_0 must match const 'agent', got '{componentsschemas_diagnosis_actor_type_0}'"
                    )
                return componentsschemas_diagnosis_actor_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "person"):
                    raise TypeError()
                componentsschemas_diagnosis_actor_type_1 = cast(Literal["person"], data)
                if componentsschemas_diagnosis_actor_type_1 != "person":
                    raise ValueError(
                        f"/components/schemas/DiagnosisActor_type_1 must match const 'person', got '{componentsschemas_diagnosis_actor_type_1}'"
                    )
                return componentsschemas_diagnosis_actor_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "proofline"):
                    raise TypeError()
                componentsschemas_diagnosis_actor_type_2 = cast(Literal["proofline"], data)
                if componentsschemas_diagnosis_actor_type_2 != "proofline":
                    raise ValueError(
                        f"/components/schemas/DiagnosisActor_type_2 must match const 'proofline', got '{componentsschemas_diagnosis_actor_type_2}'"
                    )
                return componentsschemas_diagnosis_actor_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["agent"] | Literal["person"] | Literal["proofline"] | None | Unset, data
            )

        actor = _parse_actor(d.pop("actor", UNSET))

        def _parse_expected_by(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_by_type_0 = datetime.datetime.fromisoformat(data)

                return expected_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expected_by = _parse_expected_by(d.pop("expected_by", UNSET))

        def _parse_fix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        fix = _parse_fix(d.pop("fix", UNSET))

        late = d.pop("late", UNSET)

        def _parse_person_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        person_role = _parse_person_role(d.pop("person_role", UNSET))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        resource_types = cast(list[str], d.pop("resource_types", UNSET))

        def _parse_sentence(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sentence = _parse_sentence(d.pop("sentence", UNSET))

        def _parse_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                since_type_0 = datetime.datetime.fromisoformat(data)

                return since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        since = _parse_since(d.pop("since", UNSET))

        setup_step = cls(
            state=state,
            step=step,
            actor=actor,
            expected_by=expected_by,
            fix=fix,
            late=late,
            person_role=person_role,
            reason=reason,
            resource_types=resource_types,
            sentence=sentence,
            since=since,
        )

        setup_step.additional_properties = d
        return setup_step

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
