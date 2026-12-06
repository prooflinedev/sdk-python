from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.handoff_status import HandoffStatus
from ..models.learning_decision_action import LearningDecisionAction

T = TypeVar("T", bound="LearningDecisionHandoff")


@_attrs_define
class LearningDecisionHandoff:
    """
    Attributes:
        confirmation_url (str): Open this URL to review the sentence and explicitly submit the requested decision.
        decision (LearningDecisionAction):
        learning_id (UUID):
        repository_full_name (str):
        repository_id (UUID):
        sentence (str):
        status (HandoffStatus):
    """

    confirmation_url: str
    decision: LearningDecisionAction
    learning_id: UUID
    repository_full_name: str
    repository_id: UUID
    sentence: str
    status: HandoffStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        confirmation_url = self.confirmation_url

        decision = self.decision.value

        learning_id = str(self.learning_id)

        repository_full_name = self.repository_full_name

        repository_id = str(self.repository_id)

        sentence = self.sentence

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "confirmation_url": confirmation_url,
                "decision": decision,
                "learning_id": learning_id,
                "repository_full_name": repository_full_name,
                "repository_id": repository_id,
                "sentence": sentence,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        confirmation_url = d.pop("confirmation_url")

        decision = LearningDecisionAction(d.pop("decision"))

        learning_id = UUID(d.pop("learning_id"))

        repository_full_name = d.pop("repository_full_name")

        repository_id = UUID(d.pop("repository_id"))

        sentence = d.pop("sentence")

        status = HandoffStatus(d.pop("status"))

        learning_decision_handoff = cls(
            confirmation_url=confirmation_url,
            decision=decision,
            learning_id=learning_id,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            sentence=sentence,
            status=status,
        )

        learning_decision_handoff.additional_properties = d
        return learning_decision_handoff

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
