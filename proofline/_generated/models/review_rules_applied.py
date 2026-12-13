from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.rule_applied import RuleApplied


T = TypeVar("T", bound="ReviewRulesApplied")


@_attrs_define
class ReviewRulesApplied:
    """Every rule and guideline file a review used or skipped.

    Attributes:
        rules (list[RuleApplied]): In the Check's order: rules by owner from widest to the repository,
             configuration-file and built-in rules, guideline files, then learned
             rules.
        unread_guideline_files (int): Guideline files found past the read limit, which the review counted
             without reading.
    """

    rules: list[RuleApplied]
    unread_guideline_files: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        unread_guideline_files = self.unread_guideline_files

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rules": rules,
                "unread_guideline_files": unread_guideline_files,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_applied import RuleApplied  # noqa: PLC0415

        d = dict(src_dict)
        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = RuleApplied.from_dict(rules_item_data)

            rules.append(rules_item)

        unread_guideline_files = d.pop("unread_guideline_files")

        review_rules_applied = cls(
            rules=rules,
            unread_guideline_files=unread_guideline_files,
        )

        review_rules_applied.additional_properties = d
        return review_rules_applied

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
