from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.handoff_learning_state_type_0 import HandoffLearningStateType0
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
        learning_state (HandoffLearningStateType0 | Literal['APPROVED'] | Literal['EXPIRED'] | Literal['OPEN'] |
            Literal['RETIRED'] | Unset):  Default: 'OPEN'.
        reviews_read_review_md (bool | Unset): Whether this organization's reviews read `REVIEW.md`. False when
             guideline files are set to `IGNORE`: an approval still opens its pull
             request, but no review applies the rule until guideline reads are on. Default: False.
    """

    confirmation_url: str
    decision: LearningDecisionAction
    learning_id: UUID
    repository_full_name: str
    repository_id: UUID
    sentence: str
    status: HandoffStatus
    returned: LearningReturn | None | Unset = UNSET
    learning_state: (
        HandoffLearningStateType0
        | Literal["APPROVED"]
        | Literal["EXPIRED"]
        | Literal["OPEN"]
        | Literal["RETIRED"]
        | Unset
    ) = "OPEN"
    reviews_read_review_md: bool | Unset = False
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

        learning_state: (
            Literal["APPROVED"]
            | Literal["EXPIRED"]
            | Literal["OPEN"]
            | Literal["RETIRED"]
            | str
            | Unset
        )
        if isinstance(self.learning_state, Unset):
            learning_state = UNSET
        elif isinstance(self.learning_state, HandoffLearningStateType0):
            learning_state = self.learning_state.value
        else:
            learning_state = self.learning_state

        reviews_read_review_md = self.reviews_read_review_md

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
        if learning_state is not UNSET:
            field_dict["learning_state"] = learning_state
        if reviews_read_review_md is not UNSET:
            field_dict["reviews_read_review_md"] = reviews_read_review_md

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

        def _parse_learning_state(
            data: object,
        ) -> (
            HandoffLearningStateType0
            | Literal["APPROVED"]
            | Literal["EXPIRED"]
            | Literal["OPEN"]
            | Literal["RETIRED"]
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_handoff_learning_state_type_0 = HandoffLearningStateType0(data)

                return componentsschemas_handoff_learning_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "OPEN"):
                    raise TypeError()
                componentsschemas_handoff_learning_state_type_1 = cast(Literal["OPEN"], data)
                if componentsschemas_handoff_learning_state_type_1 != "OPEN":
                    raise ValueError(
                        f"/components/schemas/HandoffLearningState_type_1 must match const 'OPEN', got '{componentsschemas_handoff_learning_state_type_1}'"
                    )
                return componentsschemas_handoff_learning_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "APPROVED"):
                    raise TypeError()
                componentsschemas_handoff_learning_state_type_2 = cast(Literal["APPROVED"], data)
                if componentsschemas_handoff_learning_state_type_2 != "APPROVED":
                    raise ValueError(
                        f"/components/schemas/HandoffLearningState_type_2 must match const 'APPROVED', got '{componentsschemas_handoff_learning_state_type_2}'"
                    )
                return componentsschemas_handoff_learning_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "RETIRED"):
                    raise TypeError()
                componentsschemas_handoff_learning_state_type_3 = cast(Literal["RETIRED"], data)
                if componentsschemas_handoff_learning_state_type_3 != "RETIRED":
                    raise ValueError(
                        f"/components/schemas/HandoffLearningState_type_3 must match const 'RETIRED', got '{componentsschemas_handoff_learning_state_type_3}'"
                    )
                return componentsschemas_handoff_learning_state_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "EXPIRED"):
                raise TypeError()
            componentsschemas_handoff_learning_state_type_4 = cast(Literal["EXPIRED"], data)
            if componentsschemas_handoff_learning_state_type_4 != "EXPIRED":
                raise ValueError(
                    f"/components/schemas/HandoffLearningState_type_4 must match const 'EXPIRED', got '{componentsschemas_handoff_learning_state_type_4}'"
                )
            return componentsschemas_handoff_learning_state_type_4

        learning_state = _parse_learning_state(d.pop("learning_state", UNSET))

        reviews_read_review_md = d.pop("reviews_read_review_md", UNSET)

        learning_decision_handoff = cls(
            confirmation_url=confirmation_url,
            decision=decision,
            learning_id=learning_id,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            sentence=sentence,
            status=status,
            returned=returned,
            learning_state=learning_state,
            reviews_read_review_md=reviews_read_review_md,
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
