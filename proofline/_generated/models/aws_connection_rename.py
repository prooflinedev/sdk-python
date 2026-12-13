from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AwsConnectionRename")


@_attrs_define
class AwsConnectionRename:
    """
    Attributes:
        display_name (None | str): Up to 80 UTF-16 code units. Null or a blank label clears the name.
    """

    display_name: None | str

    def to_dict(self) -> dict[str, Any]:
        display_name: None | str
        display_name = self.display_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "display_name": display_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_display_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        display_name = _parse_display_name(d.pop("display_name"))

        aws_connection_rename = cls(
            display_name=display_name,
        )

        return aws_connection_rename
