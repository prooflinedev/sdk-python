from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.walkthrough_summary_text import WalkthroughSummaryText


T = TypeVar("T", bound="WalkthroughSummaryCitation")


@_attrs_define
class WalkthroughSummaryCitation:
    """
    Attributes:
        commit_sha (str):
        end_line (int):
        path (WalkthroughSummaryText):
        repository_id (UUID):
        side (str):
        start_line (int):
    """

    commit_sha: str
    end_line: int
    path: WalkthroughSummaryText
    repository_id: UUID
    side: str
    start_line: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        commit_sha = self.commit_sha

        end_line = self.end_line

        path = self.path.to_dict()

        repository_id = str(self.repository_id)

        side = self.side

        start_line = self.start_line

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "commit_sha": commit_sha,
                "end_line": end_line,
                "path": path,
                "repository_id": repository_id,
                "side": side,
                "start_line": start_line,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        end_line = d.pop("end_line")

        path = WalkthroughSummaryText.from_dict(d.pop("path"))

        repository_id = UUID(d.pop("repository_id"))

        side = d.pop("side")

        start_line = d.pop("start_line")

        walkthrough_summary_citation = cls(
            commit_sha=commit_sha,
            end_line=end_line,
            path=path,
            repository_id=repository_id,
            side=side,
            start_line=start_line,
        )

        walkthrough_summary_citation.additional_properties = d
        return walkthrough_summary_citation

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
