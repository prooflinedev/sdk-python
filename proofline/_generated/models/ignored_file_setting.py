from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="IgnoredFileSetting")


@_attrs_define
class IgnoredFileSetting:
    """A setting the resolver ignored in the pinned repository file.

    Attributes:
        commit_sha (str): Commit at which Proofline read the file.
        key (str): Canonical setting key.
        path (str): Repository-relative configuration file path.
        reason (str): Rejection code, such as `locked`, `file_cannot_own` or `missing_file_line`.
        line (int | None | Unset): One-based line of the setting, or null when the capture lacks its line.
        locked_by (Any | Unset): For a locked key, the public source of the lock.
    """

    commit_sha: str
    key: str
    path: str
    reason: str
    line: int | None | Unset = UNSET
    locked_by: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        commit_sha = self.commit_sha

        key = self.key

        path = self.path

        reason = self.reason

        line: int | None | Unset
        if isinstance(self.line, Unset):
            line = UNSET
        else:
            line = self.line

        locked_by = self.locked_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "commit_sha": commit_sha,
                "key": key,
                "path": path,
                "reason": reason,
            }
        )
        if line is not UNSET:
            field_dict["line"] = line
        if locked_by is not UNSET:
            field_dict["locked_by"] = locked_by

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        key = d.pop("key")

        path = d.pop("path")

        reason = d.pop("reason")

        def _parse_line(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        line = _parse_line(d.pop("line", UNSET))

        locked_by = d.pop("locked_by", UNSET)

        ignored_file_setting = cls(
            commit_sha=commit_sha,
            key=key,
            path=path,
            reason=reason,
            line=line,
            locked_by=locked_by,
        )

        ignored_file_setting.additional_properties = d
        return ignored_file_setting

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
