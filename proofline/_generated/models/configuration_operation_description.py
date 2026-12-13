from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationOperationDescription")


@_attrs_define
class ConfigurationOperationDescription:
    """One configuration operation: what a change to it takes and, when the
    caller may read it, the value it would change.

       Attributes:
           area (str): The configuration area, such as `REPOSITORY_REVIEW_SETTINGS`.
           current (Any): The value the operation would change, or `null` with `unreadable`.
           input_schema (Any): The JSON Schema of the operation's request body, or `null` when it
                takes none.
           method (str): The HTTP method of the operation's route.
           operation (str): The operation's catalog name.
           path (str): The operation's route with the organization and the given parameters
                filled in.
           sensitivity (str): `ORDINARY` for a setting an agent applies, `SENSITIVE` for one that
                waits for an administrator's approval.
           summary (str): One sentence on what the operation changes.
           revision (None | str | Unset): The revision of `current`, to send as a change's expected revision.
           unreadable (None | str | Unset): Why no current value is given for an operation an agent cannot read.
    """

    area: str
    current: Any
    input_schema: Any
    method: str
    operation: str
    path: str
    sensitivity: str
    summary: str
    revision: None | str | Unset = UNSET
    unreadable: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        area = self.area

        current = self.current

        input_schema = self.input_schema

        method = self.method

        operation = self.operation

        path = self.path

        sensitivity = self.sensitivity

        summary = self.summary

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        unreadable: None | str | Unset
        if isinstance(self.unreadable, Unset):
            unreadable = UNSET
        else:
            unreadable = self.unreadable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "area": area,
                "current": current,
                "input_schema": input_schema,
                "method": method,
                "operation": operation,
                "path": path,
                "sensitivity": sensitivity,
                "summary": summary,
            }
        )
        if revision is not UNSET:
            field_dict["revision"] = revision
        if unreadable is not UNSET:
            field_dict["unreadable"] = unreadable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        area = d.pop("area")

        current = d.pop("current")

        input_schema = d.pop("input_schema")

        method = d.pop("method")

        operation = d.pop("operation")

        path = d.pop("path")

        sensitivity = d.pop("sensitivity")

        summary = d.pop("summary")

        def _parse_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_unreadable(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unreadable = _parse_unreadable(d.pop("unreadable", UNSET))

        configuration_operation_description = cls(
            area=area,
            current=current,
            input_schema=input_schema,
            method=method,
            operation=operation,
            path=path,
            sensitivity=sensitivity,
            summary=summary,
            revision=revision,
            unreadable=unreadable,
        )

        configuration_operation_description.additional_properties = d
        return configuration_operation_description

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
