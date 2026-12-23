from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WalkthroughReference")


@_attrs_define
class WalkthroughReference:
    """A destination built from the admitted repository. The title is repository
    content and must pass the same scan as the sentence using it.

       Attributes:
           untrusted_text (str):
           url (str):
    """

    untrusted_text: str
    url: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        untrusted_text = self.untrusted_text

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "untrusted_text": untrusted_text,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        untrusted_text = d.pop("untrusted_text")

        url = d.pop("url")

        walkthrough_reference = cls(
            untrusted_text=untrusted_text,
            url=url,
        )

        walkthrough_reference.additional_properties = d
        return walkthrough_reference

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
