from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AskCodebase")


@_attrs_define
class AskCodebase:
    """
    Attributes:
        question (str): The question, at most 4,000 characters.
        repository (str): Full repository path, including subgroups, in the selected organization.
        commit (None | str | Unset): Give the full SHA of a commit with a complete or partial navigation index.
             A saved, completed codebase wiki build also makes that SHA eligible, even if its navigation index was removed.
             The index or wiki build must belong to the requested repository in the selected organization.
             For a new question, omit this field to use the commit of that repository's
             newest usable navigation index, which may be older than the branch head.
    """

    question: str
    repository: str
    commit: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        question = self.question

        repository = self.repository

        commit: None | str | Unset
        if isinstance(self.commit, Unset):
            commit = UNSET
        else:
            commit = self.commit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "question": question,
                "repository": repository,
            }
        )
        if commit is not UNSET:
            field_dict["commit"] = commit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        question = d.pop("question")

        repository = d.pop("repository")

        def _parse_commit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit = _parse_commit(d.pop("commit", UNSET))

        ask_codebase = cls(
            question=question,
            repository=repository,
            commit=commit,
        )

        return ask_codebase
