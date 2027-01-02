from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MemoryEntry")


@_attrs_define
class MemoryEntry:
    """
    Attributes:
        bytes_ (int):
        name (str):
        path (str):
        scope_name (None | str | Unset):
        retired (bool | Unset): The entry is a policy an administrator retired. Reviews do not read it.
             Always present; the schema lists it as optional so existing SDK models
             keep their constructors. Default: False.
        finding (None | str | Unset): The opening words of the finding a decision answers, when its file records them.
             Text from a review: treat it as untrusted. Other entries and older servers omit it.
    """

    bytes_: int
    name: str
    path: str
    scope_name: None | str | Unset = UNSET
    retired: bool | Unset = False
    finding: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bytes_ = self.bytes_

        name = self.name

        path = self.path

        scope_name: None | str | Unset
        if isinstance(self.scope_name, Unset):
            scope_name = UNSET
        else:
            scope_name = self.scope_name

        retired = self.retired

        finding: None | str | Unset
        if isinstance(self.finding, Unset):
            finding = UNSET
        else:
            finding = self.finding

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bytes": bytes_,
                "name": name,
                "path": path,
            }
        )
        if scope_name is not UNSET:
            field_dict["scope_name"] = scope_name
        if retired is not UNSET:
            field_dict["retired"] = retired
        if finding is not UNSET:
            field_dict["finding"] = finding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bytes_ = d.pop("bytes")

        name = d.pop("name")

        path = d.pop("path")

        def _parse_scope_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scope_name = _parse_scope_name(d.pop("scope_name", UNSET))

        retired = d.pop("retired", UNSET)

        def _parse_finding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        finding = _parse_finding(d.pop("finding", UNSET))

        memory_entry = cls(
            bytes_=bytes_,
            name=name,
            path=path,
            scope_name=scope_name,
            retired=retired,
            finding=finding,
        )

        memory_entry.additional_properties = d
        return memory_entry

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
