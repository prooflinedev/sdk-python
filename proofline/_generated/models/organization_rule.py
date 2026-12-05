from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="OrganizationRule")


@_attrs_define
class OrganizationRule:
    """
    Attributes:
        blocks_merge (bool):
        markdown (str):
        name (str):
        path_globs (list[str]): Path patterns where the rule applies. An empty list applies to all paths.
        revision (int):
    """

    blocks_merge: bool
    markdown: str
    name: str
    path_globs: list[str]
    revision: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        blocks_merge = self.blocks_merge

        markdown = self.markdown

        name = self.name

        path_globs = self.path_globs

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "blocks_merge": blocks_merge,
                "markdown": markdown,
                "name": name,
                "path_globs": path_globs,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        blocks_merge = d.pop("blocks_merge")

        markdown = d.pop("markdown")

        name = d.pop("name")

        path_globs = cast(list[str], d.pop("path_globs"))

        revision = d.pop("revision")

        organization_rule = cls(
            blocks_merge=blocks_merge,
            markdown=markdown,
            name=name,
            path_globs=path_globs,
            revision=revision,
        )

        organization_rule.additional_properties = d
        return organization_rule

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
