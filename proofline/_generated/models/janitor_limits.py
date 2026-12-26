from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JanitorLimits")


@_attrs_define
class JanitorLimits:
    """
    Attributes:
        largest_files (int | Unset):  Default: 20.
        largest_lines (int | Unset): No change is ever larger than this. Default: 1000.
        open_drafts (int | Unset): Drafts open at once in this repository. Default: 2.
        per_week (int | Unset):  Default: 5.
        small_files (int | Unset):  Default: 5.
        small_lines (int | Unset): A change within both counts as small. Default: 200.
    """

    largest_files: int | Unset = 20
    largest_lines: int | Unset = 1000
    open_drafts: int | Unset = 2
    per_week: int | Unset = 5
    small_files: int | Unset = 5
    small_lines: int | Unset = 200
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        largest_files = self.largest_files

        largest_lines = self.largest_lines

        open_drafts = self.open_drafts

        per_week = self.per_week

        small_files = self.small_files

        small_lines = self.small_lines

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if largest_files is not UNSET:
            field_dict["largest_files"] = largest_files
        if largest_lines is not UNSET:
            field_dict["largest_lines"] = largest_lines
        if open_drafts is not UNSET:
            field_dict["open_drafts"] = open_drafts
        if per_week is not UNSET:
            field_dict["per_week"] = per_week
        if small_files is not UNSET:
            field_dict["small_files"] = small_files
        if small_lines is not UNSET:
            field_dict["small_lines"] = small_lines

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        largest_files = d.pop("largest_files", UNSET)

        largest_lines = d.pop("largest_lines", UNSET)

        open_drafts = d.pop("open_drafts", UNSET)

        per_week = d.pop("per_week", UNSET)

        small_files = d.pop("small_files", UNSET)

        small_lines = d.pop("small_lines", UNSET)

        janitor_limits = cls(
            largest_files=largest_files,
            largest_lines=largest_lines,
            open_drafts=open_drafts,
            per_week=per_week,
            small_files=small_files,
            small_lines=small_lines,
        )

        janitor_limits.additional_properties = d
        return janitor_limits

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
