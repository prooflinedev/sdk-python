from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.learning_decision_action import LearningDecisionAction

T = TypeVar("T", bound="LearningDecisionRequest")


@_attrs_define
class LearningDecisionRequest:
    """
    Attributes:
        decision (LearningDecisionAction):
    """

    decision: LearningDecisionAction

    def to_dict(self) -> dict[str, Any]:
        decision = self.decision.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "decision": decision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        decision = LearningDecisionAction(d.pop("decision"))

        learning_decision_request = cls(
            decision=decision,
        )

        return learning_decision_request
