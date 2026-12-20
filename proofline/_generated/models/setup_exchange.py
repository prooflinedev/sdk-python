from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupExchange")


@_attrs_define
class SetupExchange:
    """
    Attributes:
        applied (bool):
        editable (bool):
        kept_after_revision (bool):
        turn_id (UUID):
        assistant (None | str | Unset):
        user (None | str | Unset):
    """

    applied: bool
    editable: bool
    kept_after_revision: bool
    turn_id: UUID
    assistant: None | str | Unset = UNSET
    user: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        applied = self.applied

        editable = self.editable

        kept_after_revision = self.kept_after_revision

        turn_id = str(self.turn_id)

        assistant: None | str | Unset
        if isinstance(self.assistant, Unset):
            assistant = UNSET
        else:
            assistant = self.assistant

        user: None | str | Unset
        if isinstance(self.user, Unset):
            user = UNSET
        else:
            user = self.user

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applied": applied,
                "editable": editable,
                "kept_after_revision": kept_after_revision,
                "turn_id": turn_id,
            }
        )
        if assistant is not UNSET:
            field_dict["assistant"] = assistant
        if user is not UNSET:
            field_dict["user"] = user

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        applied = d.pop("applied")

        editable = d.pop("editable")

        kept_after_revision = d.pop("kept_after_revision")

        turn_id = UUID(d.pop("turn_id"))

        def _parse_assistant(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assistant = _parse_assistant(d.pop("assistant", UNSET))

        def _parse_user(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user = _parse_user(d.pop("user", UNSET))

        setup_exchange = cls(
            applied=applied,
            editable=editable,
            kept_after_revision=kept_after_revision,
            turn_id=turn_id,
            assistant=assistant,
            user=user,
        )

        setup_exchange.additional_properties = d
        return setup_exchange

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
