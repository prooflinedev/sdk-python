from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ScorecardPreferencesUpdateType3")


@_attrs_define
class ScorecardPreferencesUpdateType3:
    """
    Attributes:
        always_post_scorecard_comment (bool):
    """

    always_post_scorecard_comment: bool

    def to_dict(self) -> dict[str, Any]:
        always_post_scorecard_comment = self.always_post_scorecard_comment

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "always_post_scorecard_comment": always_post_scorecard_comment,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        always_post_scorecard_comment = d.pop("always_post_scorecard_comment")

        scorecard_preferences_update_type_3 = cls(
            always_post_scorecard_comment=always_post_scorecard_comment,
        )

        return scorecard_preferences_update_type_3
