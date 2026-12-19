from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.inline_policy import InlinePolicy
from ..models.unchecked_dimension import UncheckedDimension

T = TypeVar("T", bound="ScorecardPreferences")


@_attrs_define
class ScorecardPreferences:
    """
    Attributes:
        ignored_unchecked_dimensions (list[UncheckedDimension]):
        inline_policy (InlinePolicy):
        svg_tags_enabled (bool):
    """

    ignored_unchecked_dimensions: list[UncheckedDimension]
    inline_policy: InlinePolicy
    svg_tags_enabled: bool

    def to_dict(self) -> dict[str, Any]:
        ignored_unchecked_dimensions = []
        for ignored_unchecked_dimensions_item_data in self.ignored_unchecked_dimensions:
            ignored_unchecked_dimensions_item = ignored_unchecked_dimensions_item_data.value
            ignored_unchecked_dimensions.append(ignored_unchecked_dimensions_item)

        inline_policy = self.inline_policy.value

        svg_tags_enabled = self.svg_tags_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ignored_unchecked_dimensions": ignored_unchecked_dimensions,
                "inline_policy": inline_policy,
                "svg_tags_enabled": svg_tags_enabled,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ignored_unchecked_dimensions = []
        _ignored_unchecked_dimensions = d.pop("ignored_unchecked_dimensions")
        for ignored_unchecked_dimensions_item_data in _ignored_unchecked_dimensions:
            ignored_unchecked_dimensions_item = UncheckedDimension(
                ignored_unchecked_dimensions_item_data
            )

            ignored_unchecked_dimensions.append(ignored_unchecked_dimensions_item)

        inline_policy = InlinePolicy(d.pop("inline_policy"))

        svg_tags_enabled = d.pop("svg_tags_enabled")

        scorecard_preferences = cls(
            ignored_unchecked_dimensions=ignored_unchecked_dimensions,
            inline_policy=inline_policy,
            svg_tags_enabled=svg_tags_enabled,
        )

        return scorecard_preferences
