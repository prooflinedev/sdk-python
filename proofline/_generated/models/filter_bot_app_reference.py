from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="FilterBotAppReference")


@_attrs_define
class FilterBotAppReference:
    """
    Attributes:
        app_id (int):
        slug (str):
    """

    app_id: int
    slug: str

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        slug = self.slug

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "app_id": app_id,
                "slug": slug,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("app_id")

        slug = d.pop("slug")

        filter_bot_app_reference = cls(
            app_id=app_id,
            slug=slug,
        )

        return filter_bot_app_reference
