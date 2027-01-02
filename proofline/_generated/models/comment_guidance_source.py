from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.comment_guidance_kind import CommentGuidanceKind

T = TypeVar("T", bound="CommentGuidanceSource")


@_attrs_define
class CommentGuidanceSource:
    """A review comment or merge request note on its recorded host.

    Attributes:
        kind (CommentGuidanceKind): The kinds of stored comment a review may be shown as guidance.
        pull_request_number (int): The merged pull request number or merge request IID in this repository or project.
        url (str): The link to the comment on the recorded source host.
    """

    kind: CommentGuidanceKind
    pull_request_number: int
    url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        pull_request_number = self.pull_request_number

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "pull_request_number": pull_request_number,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = CommentGuidanceKind(d.pop("kind"))

        pull_request_number = d.pop("pull_request_number")

        url = d.pop("url")

        comment_guidance_source = cls(
            kind=kind,
            pull_request_number=pull_request_number,
            url=url,
        )

        comment_guidance_source.additional_properties = d
        return comment_guidance_source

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
