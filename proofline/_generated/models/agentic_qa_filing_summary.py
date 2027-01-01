from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agentic_qa_publication_state import AgenticQaPublicationState
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgenticQaFilingSummary")


@_attrs_define
class AgenticQaFilingSummary:
    """A series' newest filing, as a setup's list names it.

    Attributes:
        state (AgenticQaPublicationState): A publication as a read reports it: the stored stage, except that a
             queued filing whose run ended without sending reads `FAILED`, and one
             whose run ended after the send intent reads `UNCERTAIN`, since that run
             does not prove GitHub refused the POST.
        issue_number (int | None | Unset): The GitHub issue; present only when `state` is `FILED`.
    """

    state: AgenticQaPublicationState
    issue_number: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        issue_number: int | None | Unset
        if isinstance(self.issue_number, Unset):
            issue_number = UNSET
        else:
            issue_number = self.issue_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if issue_number is not UNSET:
            field_dict["issue_number"] = issue_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = AgenticQaPublicationState(d.pop("state"))

        def _parse_issue_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        issue_number = _parse_issue_number(d.pop("issue_number", UNSET))

        agentic_qa_filing_summary = cls(
            state=state,
            issue_number=issue_number,
        )

        agentic_qa_filing_summary.additional_properties = d
        return agentic_qa_filing_summary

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
