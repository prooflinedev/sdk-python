from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.inline_policy import InlinePolicy

T = TypeVar("T", bound="ScorecardPreferencesUpdateType1")


@_attrs_define
class ScorecardPreferencesUpdateType1:
    """
    Attributes:
        inline_policy (InlinePolicy):
    """

    inline_policy: InlinePolicy

    def to_dict(self) -> dict[str, Any]:
        inline_policy = self.inline_policy.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "inline_policy": inline_policy,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        inline_policy = InlinePolicy(d.pop("inline_policy"))

        scorecard_preferences_update_type_1 = cls(
            inline_policy=inline_policy,
        )

        return scorecard_preferences_update_type_1
