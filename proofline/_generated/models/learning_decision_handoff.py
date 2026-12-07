from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.handoff_status import HandoffStatus
from ..models.learning_decision_action import LearningDecisionAction
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.learning_return import LearningReturn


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
        returned (LearningReturn | None | Unset): Why this proposed learning is offered again: its latest REVIEW.md pull
            request closed without merging or could not be opened. Absent otherwise.
    """

    confirmation_url: str
    decision: LearningDecisionAction
    learning_id: UUID
    repository_full_name: str
    repository_id: UUID
    sentence: str
    status: HandoffStatus
    returned: LearningReturn | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.learning_return import LearningReturn  # noqa: PLC0415

        confirmation_url = self.confirmation_url

        decision = self.decision.value

        learning_id = str(self.learning_id)

        repository_full_name = self.repository_full_name

        repository_id = str(self.repository_id)

        sentence = self.sentence

        status = self.status.value

        returned: dict[str, Any] | None | Unset
        if isinstance(self.returned, Unset):
            returned = UNSET
        elif isinstance(self.returned, LearningReturn):
            returned = self.returned.to_dict()
        else:
            returned = self.returned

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
        if returned is not UNSET:
            field_dict["returned"] = returned

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.learning_return import LearningReturn  # noqa: PLC0415

        d = dict(src_dict)
        confirmation_url = d.pop("confirmation_url")

        decision = LearningDecisionAction(d.pop("decision"))

        learning_id = UUID(d.pop("learning_id"))

        repository_full_name = d.pop("repository_full_name")

        repository_id = UUID(d.pop("repository_id"))

        sentence = d.pop("sentence")

        status = HandoffStatus(d.pop("status"))

        def _parse_returned(data: object) -> LearningReturn | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                returned_type_0 = LearningReturn.from_dict(data)

                return returned_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LearningReturn | None | Unset, data)

        returned = _parse_returned(d.pop("returned", UNSET))

        learning_decision_handoff = cls(
            confirmation_url=confirmation_url,
            decision=decision,
            learning_id=learning_id,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            sentence=sentence,
            status=status,
            returned=returned,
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
