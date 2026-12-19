from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RuleEdit")


@_attrs_define
class RuleEdit:
    """A learned rule's text and path globs as the person approving it edited
    them.

       Attributes:
           path_globs (list[str]): At most 20 repository path globs; empty applies the rule to every
                path.
           rule_text (str): 1 to 500 characters, without URLs, fenced code or phrases that change
                review policy.
    """

    path_globs: list[str]
    rule_text: str

    def to_dict(self) -> dict[str, Any]:
        path_globs = self.path_globs

        rule_text = self.rule_text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path_globs": path_globs,
                "rule_text": rule_text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path_globs = cast(list[str], d.pop("path_globs"))

        rule_text = d.pop("rule_text")

        rule_edit = cls(
            path_globs=path_globs,
            rule_text=rule_text,
        )

        return rule_edit
