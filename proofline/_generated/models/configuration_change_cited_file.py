from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConfigurationChangeCitedFile")


@_attrs_define
class ConfigurationChangeCitedFile:
    """One repository file at an exact commit.

    Attributes:
        commit_sha (str): The full 40-character commit SHA on the repository's source host.
        path (str): The file's path, relative to the repository root.
        repository_id (UUID):
    """

    commit_sha: str
    path: str
    repository_id: UUID

    def to_dict(self) -> dict[str, Any]:
        commit_sha = self.commit_sha

        path = self.path

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "commit_sha": commit_sha,
                "path": path,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        path = d.pop("path")

        repository_id = UUID(d.pop("repository_id"))

        configuration_change_cited_file = cls(
            commit_sha=commit_sha,
            path=path,
            repository_id=repository_id,
        )

        return configuration_change_cited_file
