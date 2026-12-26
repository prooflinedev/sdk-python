from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JanitorPaths")


@_attrs_define
class JanitorPaths:
    """
    Attributes:
        never (list[str] | Unset):
        only (list[str] | Unset): Empty means the whole repository.
    """

    never: list[str] | Unset = UNSET
    only: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        never: list[str] | Unset = UNSET
        if not isinstance(self.never, Unset):
            never = self.never

        only: list[str] | Unset = UNSET
        if not isinstance(self.only, Unset):
            only = self.only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if never is not UNSET:
            field_dict["never"] = never
        if only is not UNSET:
            field_dict["only"] = only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        never = cast(list[str], d.pop("never", UNSET))

        only = cast(list[str], d.pop("only", UNSET))

        janitor_paths = cls(
            never=never,
            only=only,
        )

        janitor_paths.additional_properties = d
        return janitor_paths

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
