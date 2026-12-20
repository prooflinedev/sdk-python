from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SendSetupMessage")


@_attrs_define
class SendSetupMessage:
    """
    Attributes:
        message (str): The person's request in their own words, 1 to 2,000 UTF-8 bytes after trimming whitespace.
        revision (int): The setup `revision` the last setup read returned.
        turn_id (None | Unset | UUID): The latest `turn.id`, when the conversation has a turn.
    """

    message: str
    revision: int
    turn_id: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        revision = self.revision

        turn_id: None | str | Unset
        if isinstance(self.turn_id, Unset):
            turn_id = UNSET
        elif isinstance(self.turn_id, UUID):
            turn_id = str(self.turn_id)
        else:
            turn_id = self.turn_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "revision": revision,
            }
        )
        if turn_id is not UNSET:
            field_dict["turn_id"] = turn_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message = d.pop("message")

        revision = d.pop("revision")

        def _parse_turn_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                turn_id_type_0 = UUID(data)

                return turn_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        turn_id = _parse_turn_id(d.pop("turn_id", UNSET))

        send_setup_message = cls(
            message=message,
            revision=revision,
            turn_id=turn_id,
        )

        return send_setup_message
