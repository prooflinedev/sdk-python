from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gate_requirement_person import GateRequirementPerson


T = TypeVar("T", bound="GateRequirementExceptionEnd")


@_attrs_define
class GateRequirementExceptionEnd:
    """How a person ended an exception early.

    Attributes:
        ended_at (datetime.datetime):
        ended_by (GateRequirementPerson): A Proofline user, by stable id; the login and name are display metadata.
        reason (str): Why the person ended it, in their words.
    """

    ended_at: datetime.datetime
    ended_by: GateRequirementPerson
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ended_at = self.ended_at.isoformat()

        ended_by = self.ended_by.to_dict()

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ended_at": ended_at,
                "ended_by": ended_by,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415

        d = dict(src_dict)
        ended_at = datetime.datetime.fromisoformat(d.pop("ended_at"))

        ended_by = GateRequirementPerson.from_dict(d.pop("ended_by"))

        reason = d.pop("reason")

        gate_requirement_exception_end = cls(
            ended_at=ended_at,
            ended_by=ended_by,
            reason=reason,
        )

        gate_requirement_exception_end.additional_properties = d
        return gate_requirement_exception_end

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
