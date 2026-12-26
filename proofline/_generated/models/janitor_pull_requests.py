from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="JanitorPullRequests")


@_attrs_define
class JanitorPullRequests:
    """
    Attributes:
        labels (list[str] | Unset):
        request_reviewers (bool | Unset): Request a review from the people who know the code. Default: True.
        title_prefix (str | Unset): Prefix of the title, such as "chore: ". Empty for none. Default: ''.
    """

    labels: list[str] | Unset = UNSET
    request_reviewers: bool | Unset = True
    title_prefix: str | Unset = ""
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        labels: list[str] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels

        request_reviewers = self.request_reviewers

        title_prefix = self.title_prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if labels is not UNSET:
            field_dict["labels"] = labels
        if request_reviewers is not UNSET:
            field_dict["request_reviewers"] = request_reviewers
        if title_prefix is not UNSET:
            field_dict["title_prefix"] = title_prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        labels = cast(list[str], d.pop("labels", UNSET))

        request_reviewers = d.pop("request_reviewers", UNSET)

        title_prefix = d.pop("title_prefix", UNSET)

        janitor_pull_requests = cls(
            labels=labels,
            request_reviewers=request_reviewers,
            title_prefix=title_prefix,
        )

        janitor_pull_requests.additional_properties = d
        return janitor_pull_requests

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
