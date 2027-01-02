from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.setup_next_tool_arguments import SetupNextToolArguments


T = TypeVar("T", bound="SetupNextTool")


@_attrs_define
class SetupNextTool:
    """
    Attributes:
        arguments (SetupNextToolArguments):
        name (str):
    """

    arguments: SetupNextToolArguments
    name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        arguments = self.arguments.to_dict()

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "arguments": arguments,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_next_tool_arguments import SetupNextToolArguments  # noqa: PLC0415

        d = dict(src_dict)
        arguments = SetupNextToolArguments.from_dict(d.pop("arguments"))

        name = d.pop("name")

        setup_next_tool = cls(
            arguments=arguments,
            name=name,
        )

        setup_next_tool.additional_properties = d
        return setup_next_tool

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
