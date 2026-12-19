from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.rule_input import RuleInput


T = TypeVar("T", bound="UpdateReviewRule")


@_attrs_define
class UpdateReviewRule:
    """
    Attributes:
        content (RuleInput):
        expected_revision (int):
        locked (bool):
    """

    content: RuleInput
    expected_revision: int
    locked: bool

    def to_dict(self) -> dict[str, Any]:
        content = self.content.to_dict()

        expected_revision = self.expected_revision

        locked = self.locked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
                "expected_revision": expected_revision,
                "locked": locked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rule_input import RuleInput  # noqa: PLC0415

        d = dict(src_dict)
        content = RuleInput.from_dict(d.pop("content"))

        expected_revision = d.pop("expected_revision")

        locked = d.pop("locked")

        update_review_rule = cls(
            content=content,
            expected_revision=expected_revision,
            locked=locked,
        )

        return update_review_rule
