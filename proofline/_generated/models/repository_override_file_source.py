from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RepositoryOverrideFileSource")


@_attrs_define
class RepositoryOverrideFileSource:
    """The pinned `.proofline.yaml` line that declares a file override.

    Attributes:
        commit_sha (str): The default-branch commit whose recorded file the read used.
        line (int): One-based line of the setting in the file at that commit.
        path (str):
    """

    commit_sha: str
    line: int
    path: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        commit_sha = self.commit_sha

        line = self.line

        path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "commit_sha": commit_sha,
                "line": line,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        line = d.pop("line")

        path = d.pop("path")

        repository_override_file_source = cls(
            commit_sha=commit_sha,
            line=line,
            path=path,
        )

        repository_override_file_source.additional_properties = d
        return repository_override_file_source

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
