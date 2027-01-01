from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ScorecardPreferencesUpdateType2")


@_attrs_define
class ScorecardPreferencesUpdateType2:
    """
    Attributes:
        ignore_unchecked_production_readiness (bool): Deprecated: accepted and ignored. An unchecked rating always shows
             in the console, so this changes nothing.
    """

    ignore_unchecked_production_readiness: bool

    def to_dict(self) -> dict[str, Any]:
        ignore_unchecked_production_readiness = self.ignore_unchecked_production_readiness

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ignore_unchecked_production_readiness": ignore_unchecked_production_readiness,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ignore_unchecked_production_readiness = d.pop("ignore_unchecked_production_readiness")

        scorecard_preferences_update_type_2 = cls(
            ignore_unchecked_production_readiness=ignore_unchecked_production_readiness,
        )

        return scorecard_preferences_update_type_2
