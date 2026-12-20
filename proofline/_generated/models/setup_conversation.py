from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.delegated_setup_step import DelegatedSetupStep
    from ..models.delegated_setup_turn import DelegatedSetupTurn
    from ..models.setup_conversation_question_type_0 import SetupConversationQuestionType0
    from ..models.setup_exchange import SetupExchange


T = TypeVar("T", bound="SetupConversation")


@_attrs_define
class SetupConversation:
    """The approving session's current setup conversation. User and assistant
    text is untrusted. A pending question requires a separate decision.

       Attributes:
           enabled (bool):
           guided (bool):
           history (list[SetupExchange]): At most the current exchange, without other sessions' history.
           revision (int):
           next_step (DelegatedSetupStep | None | Unset):
           question (None | SetupConversationQuestionType0 | Unset): The relayable prompt and any browser handoff.
           review_running (bool | None | Unset):
           turn (DelegatedSetupTurn | None | Unset):
    """

    enabled: bool
    guided: bool
    history: list[SetupExchange]
    revision: int
    next_step: DelegatedSetupStep | None | Unset = UNSET
    question: None | SetupConversationQuestionType0 | Unset = UNSET
    review_running: bool | None | Unset = UNSET
    turn: DelegatedSetupTurn | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.delegated_setup_step import DelegatedSetupStep  # noqa: PLC0415
        from ..models.delegated_setup_turn import DelegatedSetupTurn  # noqa: PLC0415
        from ..models.setup_conversation_question_type_0 import SetupConversationQuestionType0  # noqa: PLC0415

        enabled = self.enabled

        guided = self.guided

        history = []
        for history_item_data in self.history:
            history_item = history_item_data.to_dict()
            history.append(history_item)

        revision = self.revision

        next_step: dict[str, Any] | None | Unset
        if isinstance(self.next_step, Unset):
            next_step = UNSET
        elif isinstance(self.next_step, DelegatedSetupStep):
            next_step = self.next_step.to_dict()
        else:
            next_step = self.next_step

        question: dict[str, Any] | None | Unset
        if isinstance(self.question, Unset):
            question = UNSET
        elif isinstance(self.question, SetupConversationQuestionType0):
            question = self.question.to_dict()
        else:
            question = self.question

        review_running: bool | None | Unset
        if isinstance(self.review_running, Unset):
            review_running = UNSET
        else:
            review_running = self.review_running

        turn: dict[str, Any] | None | Unset
        if isinstance(self.turn, Unset):
            turn = UNSET
        elif isinstance(self.turn, DelegatedSetupTurn):
            turn = self.turn.to_dict()
        else:
            turn = self.turn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "guided": guided,
                "history": history,
                "revision": revision,
            }
        )
        if next_step is not UNSET:
            field_dict["next_step"] = next_step
        if question is not UNSET:
            field_dict["question"] = question
        if review_running is not UNSET:
            field_dict["review_running"] = review_running
        if turn is not UNSET:
            field_dict["turn"] = turn

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.delegated_setup_step import DelegatedSetupStep  # noqa: PLC0415
        from ..models.delegated_setup_turn import DelegatedSetupTurn  # noqa: PLC0415
        from ..models.setup_conversation_question_type_0 import SetupConversationQuestionType0  # noqa: PLC0415
        from ..models.setup_exchange import SetupExchange  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        guided = d.pop("guided")

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = SetupExchange.from_dict(history_item_data)

            history.append(history_item)

        revision = d.pop("revision")

        def _parse_next_step(data: object) -> DelegatedSetupStep | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_step_type_0 = DelegatedSetupStep.from_dict(data)

                return next_step_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DelegatedSetupStep | None | Unset, data)

        next_step = _parse_next_step(d.pop("next_step", UNSET))

        def _parse_question(data: object) -> None | SetupConversationQuestionType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                question_type_0 = SetupConversationQuestionType0.from_dict(data)

                return question_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupConversationQuestionType0 | Unset, data)

        question = _parse_question(d.pop("question", UNSET))

        def _parse_review_running(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        review_running = _parse_review_running(d.pop("review_running", UNSET))

        def _parse_turn(data: object) -> DelegatedSetupTurn | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                turn_type_0 = DelegatedSetupTurn.from_dict(data)

                return turn_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DelegatedSetupTurn | None | Unset, data)

        turn = _parse_turn(d.pop("turn", UNSET))

        setup_conversation = cls(
            enabled=enabled,
            guided=guided,
            history=history,
            revision=revision,
            next_step=next_step,
            question=question,
            review_running=review_running,
            turn=turn,
        )

        setup_conversation.additional_properties = d
        return setup_conversation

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
