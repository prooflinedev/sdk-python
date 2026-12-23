from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reviewed_change_kind import ReviewedChangeKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewedChange")


@_attrs_define
class ReviewedChange:
    """The pull request or merge request a review ran on, named as the
    repository's recorded provider names it.

       Attributes:
           kind (ReviewedChangeKind):
           number (int): The pull request number, or the merge request IID.
           provider (str):
           url (None | str | Unset): The change on the host the organization registered for the provider.
    """

    kind: ReviewedChangeKind
    number: int
    provider: str
    url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        number = self.number

        provider = self.provider

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "number": number,
                "provider": provider,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = ReviewedChangeKind(d.pop("kind"))

        number = d.pop("number")

        provider = d.pop("provider")

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        reviewed_change = cls(
            kind=kind,
            number=number,
            provider=provider,
            url=url,
        )

        reviewed_change.additional_properties = d
        return reviewed_change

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
