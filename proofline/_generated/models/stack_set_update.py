from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StackSetUpdate")


@_attrs_define
class StackSetUpdate:
    """The update of the `StackSet` that installed a role.

    Attributes:
        stack_set_name (str):
        template_url (None | str | Unset): The current role template when every member grants the same reads.
        update_stack_set_command (None | str | Unset): Replaces the stack set's template and keeps its parameters, so
            every
             instance keeps its own connection id and external ID override.
    """

    stack_set_name: str
    template_url: None | str | Unset = UNSET
    update_stack_set_command: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        stack_set_name = self.stack_set_name

        template_url: None | str | Unset
        if isinstance(self.template_url, Unset):
            template_url = UNSET
        else:
            template_url = self.template_url

        update_stack_set_command: None | str | Unset
        if isinstance(self.update_stack_set_command, Unset):
            update_stack_set_command = UNSET
        else:
            update_stack_set_command = self.update_stack_set_command

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "stack_set_name": stack_set_name,
            }
        )
        if template_url is not UNSET:
            field_dict["template_url"] = template_url
        if update_stack_set_command is not UNSET:
            field_dict["update_stack_set_command"] = update_stack_set_command

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stack_set_name = d.pop("stack_set_name")

        def _parse_template_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        template_url = _parse_template_url(d.pop("template_url", UNSET))

        def _parse_update_stack_set_command(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        update_stack_set_command = _parse_update_stack_set_command(
            d.pop("update_stack_set_command", UNSET)
        )

        stack_set_update = cls(
            stack_set_name=stack_set_name,
            template_url=template_url,
            update_stack_set_command=update_stack_set_command,
        )

        stack_set_update.additional_properties = d
        return stack_set_update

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
