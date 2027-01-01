from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agentic_qa_publication_state import AgenticQaPublicationState
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgenticQaIssueResult")


@_attrs_define
class AgenticQaIssueResult:
    """
    Attributes:
        state (AgenticQaPublicationState): A publication as a read reports it: the stored stage, except that a
             queued filing whose run ended without sending reads `FAILED`, and one
             whose run ended after the send intent reads `UNCERTAIN`, since that run
             does not prove GitHub refused the POST.
        issue_number (int | None | Unset):
        issue_url (None | str | Unset):
    """

    state: AgenticQaPublicationState
    issue_number: int | None | Unset = UNSET
    issue_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        issue_number: int | None | Unset
        if isinstance(self.issue_number, Unset):
            issue_number = UNSET
        else:
            issue_number = self.issue_number

        issue_url: None | str | Unset
        if isinstance(self.issue_url, Unset):
            issue_url = UNSET
        else:
            issue_url = self.issue_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "state": state,
            }
        )
        if issue_number is not UNSET:
            field_dict["issue_number"] = issue_number
        if issue_url is not UNSET:
            field_dict["issue_url"] = issue_url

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

        def _parse_issue_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issue_url = _parse_issue_url(d.pop("issue_url", UNSET))

        agentic_qa_issue_result = cls(
            state=state,
            issue_number=issue_number,
            issue_url=issue_url,
        )

        agentic_qa_issue_result.additional_properties = d
        return agentic_qa_issue_result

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
