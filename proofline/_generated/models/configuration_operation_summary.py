from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationOperationSummary")


@_attrs_define
class ConfigurationOperationSummary:
    """One configuration operation's summary. Its input schema and current value
    are not part of the list.

       Attributes:
           agent_access (Literal['apply'] | Literal['approval'] | Literal['console_only']): How an agent reaches a catalog
               operation.
           area (str): The configuration area, such as `REPOSITORY_REVIEW_SETTINGS`.
           method (str): The HTTP method of the operation's route.
           name (str): The operation's catalog name.
           parameters (list[str]): Its path parameters other than `org_id`, then the read selectors of an
                operation whose body names its target.
           path (str): The operation's route.
           sensitivity (str): `ORDINARY` for a setting an agent applies, `SENSITIVE` for one that
                waits for an administrator's approval.
           subject (str): What the operation is about: `organization`, `environment`,
                `repository`, `person` or `review`.
           summary (str): One sentence on what the operation changes.
           takes_input (bool): Whether the operation takes a request body.
           unreadable (None | str | Unset): Why an agent cannot read or apply a console-only operation directly.
    """

    agent_access: Literal["apply"] | Literal["approval"] | Literal["console_only"]
    area: str
    method: str
    name: str
    parameters: list[str]
    path: str
    sensitivity: str
    subject: str
    summary: str
    takes_input: bool
    unreadable: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agent_access: Literal["apply"] | Literal["approval"] | Literal["console_only"]
        agent_access = self.agent_access

        area = self.area

        method = self.method

        name = self.name

        parameters = self.parameters

        path = self.path

        sensitivity = self.sensitivity

        subject = self.subject

        summary = self.summary

        takes_input = self.takes_input

        unreadable: None | str | Unset
        if isinstance(self.unreadable, Unset):
            unreadable = UNSET
        else:
            unreadable = self.unreadable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agent_access": agent_access,
                "area": area,
                "method": method,
                "name": name,
                "parameters": parameters,
                "path": path,
                "sensitivity": sensitivity,
                "subject": subject,
                "summary": summary,
                "takes_input": takes_input,
            }
        )
        if unreadable is not UNSET:
            field_dict["unreadable"] = unreadable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_agent_access(
            data: object,
        ) -> Literal["apply"] | Literal["approval"] | Literal["console_only"]:
            try:
                if not (type(data) is str and data == "apply"):
                    raise TypeError()
                componentsschemas_agent_access_type_0 = cast(Literal["apply"], data)
                if componentsschemas_agent_access_type_0 != "apply":
                    raise ValueError(
                        f"/components/schemas/AgentAccess_type_0 must match const 'apply', got '{componentsschemas_agent_access_type_0}'"
                    )
                return componentsschemas_agent_access_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "approval"):
                    raise TypeError()
                componentsschemas_agent_access_type_1 = cast(Literal["approval"], data)
                if componentsschemas_agent_access_type_1 != "approval":
                    raise ValueError(
                        f"/components/schemas/AgentAccess_type_1 must match const 'approval', got '{componentsschemas_agent_access_type_1}'"
                    )
                return componentsschemas_agent_access_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "console_only"):
                raise TypeError()
            componentsschemas_agent_access_type_2 = cast(Literal["console_only"], data)
            if componentsschemas_agent_access_type_2 != "console_only":
                raise ValueError(
                    f"/components/schemas/AgentAccess_type_2 must match const 'console_only', got '{componentsschemas_agent_access_type_2}'"
                )
            return componentsschemas_agent_access_type_2

        agent_access = _parse_agent_access(d.pop("agent_access"))

        area = d.pop("area")

        method = d.pop("method")

        name = d.pop("name")

        parameters = cast(list[str], d.pop("parameters"))

        path = d.pop("path")

        sensitivity = d.pop("sensitivity")

        subject = d.pop("subject")

        summary = d.pop("summary")

        takes_input = d.pop("takes_input")

        def _parse_unreadable(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unreadable = _parse_unreadable(d.pop("unreadable", UNSET))

        configuration_operation_summary = cls(
            agent_access=agent_access,
            area=area,
            method=method,
            name=name,
            parameters=parameters,
            path=path,
            sensitivity=sensitivity,
            subject=subject,
            summary=summary,
            takes_input=takes_input,
            unreadable=unreadable,
        )

        configuration_operation_summary.additional_properties = d
        return configuration_operation_summary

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
