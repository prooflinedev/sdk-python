from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewFocus")


@_attrs_define
class ReviewFocus:
    """Explicit owner choices; absent settings preserve full coverage.

    Attributes:
        disabled_domains (list[str] | Unset):
    """

    disabled_domains: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        disabled_domains: list[str] | Unset = UNSET
        if not isinstance(self.disabled_domains, Unset):
            disabled_domains = self.disabled_domains

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if disabled_domains is not UNSET:
            field_dict["disabled_domains"] = disabled_domains

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        disabled_domains = cast(list[str], d.pop("disabled_domains", UNSET))

        review_focus = cls(
            disabled_domains=disabled_domains,
        )

        return review_focus
