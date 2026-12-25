from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AnswerSetupQuestion")


@_attrs_define
class AnswerSetupQuestion:
    """
    Attributes:
        revision (int): The setup `revision` the last setup read returned.
        turn_id (UUID): The `turn.id` whose pending question this answers.
        text (None | str | Unset): The person's own words, for a question that accepts text.
        unknown (bool | Unset): The person does not know the answer. Default: False.
        values (list[str] | Unset): Chosen candidate IDs, unchanged from the question or
             `list_setup_candidates`. A deployment question takes one.
    """

    revision: int
    turn_id: UUID
    text: None | str | Unset = UNSET
    unknown: bool | Unset = False
    values: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        revision = self.revision

        turn_id = str(self.turn_id)

        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text

        unknown = self.unknown

        values: list[str] | Unset = UNSET
        if not isinstance(self.values, Unset):
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision": revision,
                "turn_id": turn_id,
            }
        )
        if text is not UNSET:
            field_dict["text"] = text
        if unknown is not UNSET:
            field_dict["unknown"] = unknown
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        revision = d.pop("revision")

        turn_id = UUID(d.pop("turn_id"))

        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))

        unknown = d.pop("unknown", UNSET)

        values = cast(list[str], d.pop("values", UNSET))

        answer_setup_question = cls(
            revision=revision,
            turn_id=turn_id,
            text=text,
            unknown=unknown,
            values=values,
        )

        return answer_setup_question
