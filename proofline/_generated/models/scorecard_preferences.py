from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.inline_policy import InlinePolicy
from ..models.unchecked_dimension import UncheckedDimension
from ..types import UNSET, Unset

T = TypeVar("T", bound="ScorecardPreferences")


@_attrs_define
class ScorecardPreferences:
    """
    Attributes:
        ignored_unchecked_dimensions (list[UncheckedDimension]): Deprecated: accepted and ignored. An unchecked rating
            always shows in
             the console, so this stores nothing and every response is empty.
        inline_policy (InlinePolicy):
        svg_tags_enabled (bool):
        always_post_scorecard_comment (bool | Unset): Whether the repository asks for a compact scorecard comment on
            every
             reviewed pull request.
             Responses always carry it. A replacement that omits it keeps the saved value.
    """

    ignored_unchecked_dimensions: list[UncheckedDimension]
    inline_policy: InlinePolicy
    svg_tags_enabled: bool
    always_post_scorecard_comment: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        ignored_unchecked_dimensions = []
        for ignored_unchecked_dimensions_item_data in self.ignored_unchecked_dimensions:
            ignored_unchecked_dimensions_item = ignored_unchecked_dimensions_item_data.value
            ignored_unchecked_dimensions.append(ignored_unchecked_dimensions_item)

        inline_policy = self.inline_policy.value

        svg_tags_enabled = self.svg_tags_enabled

        always_post_scorecard_comment = self.always_post_scorecard_comment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ignored_unchecked_dimensions": ignored_unchecked_dimensions,
                "inline_policy": inline_policy,
                "svg_tags_enabled": svg_tags_enabled,
            }
        )
        if always_post_scorecard_comment is not UNSET:
            field_dict["always_post_scorecard_comment"] = always_post_scorecard_comment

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

        always_post_scorecard_comment = d.pop("always_post_scorecard_comment", UNSET)

        scorecard_preferences = cls(
            ignored_unchecked_dimensions=ignored_unchecked_dimensions,
            inline_policy=inline_policy,
            svg_tags_enabled=svg_tags_enabled,
            always_post_scorecard_comment=always_post_scorecard_comment,
        )

        return scorecard_preferences
