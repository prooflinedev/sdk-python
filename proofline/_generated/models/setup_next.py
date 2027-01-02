from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_next_tool import SetupNextTool


T = TypeVar("T", bound="SetupNext")


@_attrs_define
class SetupNext:
    """The one thing to do now.

    Attributes:
        actor (Literal['agent'] | Literal['person'] | Literal['proofline']): Who acts next on a setup condition or
            failure.
        sentence (str):
        check_after_seconds (int | None | Unset):
        command (None | str | Unset):
        environment (None | str | Unset):
        link (None | str | Unset): Set when a person must open a page.
        person_role (None | str | Unset):
        tool (None | SetupNextTool | Unset):
    """

    actor: Literal["agent"] | Literal["person"] | Literal["proofline"]
    sentence: str
    check_after_seconds: int | None | Unset = UNSET
    command: None | str | Unset = UNSET
    environment: None | str | Unset = UNSET
    link: None | str | Unset = UNSET
    person_role: None | str | Unset = UNSET
    tool: None | SetupNextTool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_next_tool import SetupNextTool  # noqa: PLC0415

        actor: Literal["agent"] | Literal["person"] | Literal["proofline"]
        actor = self.actor

        sentence = self.sentence

        check_after_seconds: int | None | Unset
        if isinstance(self.check_after_seconds, Unset):
            check_after_seconds = UNSET
        else:
            check_after_seconds = self.check_after_seconds

        command: None | str | Unset
        if isinstance(self.command, Unset):
            command = UNSET
        else:
            command = self.command

        environment: None | str | Unset
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        link: None | str | Unset
        if isinstance(self.link, Unset):
            link = UNSET
        else:
            link = self.link

        person_role: None | str | Unset
        if isinstance(self.person_role, Unset):
            person_role = UNSET
        else:
            person_role = self.person_role

        tool: dict[str, Any] | None | Unset
        if isinstance(self.tool, Unset):
            tool = UNSET
        elif isinstance(self.tool, SetupNextTool):
            tool = self.tool.to_dict()
        else:
            tool = self.tool

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actor": actor,
                "sentence": sentence,
            }
        )
        if check_after_seconds is not UNSET:
            field_dict["check_after_seconds"] = check_after_seconds
        if command is not UNSET:
            field_dict["command"] = command
        if environment is not UNSET:
            field_dict["environment"] = environment
        if link is not UNSET:
            field_dict["link"] = link
        if person_role is not UNSET:
            field_dict["person_role"] = person_role
        if tool is not UNSET:
            field_dict["tool"] = tool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_next_tool import SetupNextTool  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_actor(
            data: object,
        ) -> Literal["agent"] | Literal["person"] | Literal["proofline"]:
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
            if not (type(data) is str and data == "proofline"):
                raise TypeError()
            componentsschemas_diagnosis_actor_type_2 = cast(Literal["proofline"], data)
            if componentsschemas_diagnosis_actor_type_2 != "proofline":
                raise ValueError(
                    f"/components/schemas/DiagnosisActor_type_2 must match const 'proofline', got '{componentsschemas_diagnosis_actor_type_2}'"
                )
            return componentsschemas_diagnosis_actor_type_2

        actor = _parse_actor(d.pop("actor"))

        sentence = d.pop("sentence")

        def _parse_check_after_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        check_after_seconds = _parse_check_after_seconds(d.pop("check_after_seconds", UNSET))

        def _parse_command(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        command = _parse_command(d.pop("command", UNSET))

        def _parse_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment = _parse_environment(d.pop("environment", UNSET))

        def _parse_link(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        link = _parse_link(d.pop("link", UNSET))

        def _parse_person_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        person_role = _parse_person_role(d.pop("person_role", UNSET))

        def _parse_tool(data: object) -> None | SetupNextTool | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                tool_type_0 = SetupNextTool.from_dict(data)

                return tool_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupNextTool | Unset, data)

        tool = _parse_tool(d.pop("tool", UNSET))

        setup_next = cls(
            actor=actor,
            sentence=sentence,
            check_after_seconds=check_after_seconds,
            command=command,
            environment=environment,
            link=link,
            person_role=person_role,
            tool=tool,
        )

        setup_next.additional_properties = d
        return setup_next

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
