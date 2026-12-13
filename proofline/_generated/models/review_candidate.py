from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ReviewCandidate")


@_attrs_define
class ReviewCandidate:
    """One open pull request a first review can run on.

    Attributes:
        head_sha (str): The full commit SHA of the pull request's recorded head.
        pull_request_number (int):
        repository_full_name (str):
        repository_id (UUID):
        title (str): Provider text: render as text, never as markup.
    """

    head_sha: str
    pull_request_number: int
    repository_full_name: str
    repository_id: UUID
    title: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        head_sha = self.head_sha

        pull_request_number = self.pull_request_number

        repository_full_name = self.repository_full_name

        repository_id = str(self.repository_id)

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "head_sha": head_sha,
                "pull_request_number": pull_request_number,
                "repository_full_name": repository_full_name,
                "repository_id": repository_id,
                "title": title,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        head_sha = d.pop("head_sha")

        pull_request_number = d.pop("pull_request_number")

        repository_full_name = d.pop("repository_full_name")

        repository_id = UUID(d.pop("repository_id"))

        title = d.pop("title")

        review_candidate = cls(
            head_sha=head_sha,
            pull_request_number=pull_request_number,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            title=title,
        )

        review_candidate.additional_properties = d
        return review_candidate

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
