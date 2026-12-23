from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.walkthrough_summary_citation import WalkthroughSummaryCitation
    from ..models.walkthrough_summary_text import WalkthroughSummaryText


T = TypeVar("T", bound="WalkthroughSummaryExplanation")


@_attrs_define
class WalkthroughSummaryExplanation:
    """
    Attributes:
        citation (WalkthroughSummaryCitation):
        text (WalkthroughSummaryText):
    """

    citation: WalkthroughSummaryCitation
    text: WalkthroughSummaryText
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        citation = self.citation.to_dict()

        text = self.text.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "citation": citation,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_summary_citation import WalkthroughSummaryCitation  # noqa: PLC0415
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        d = dict(src_dict)
        citation = WalkthroughSummaryCitation.from_dict(d.pop("citation"))

        text = WalkthroughSummaryText.from_dict(d.pop("text"))

        walkthrough_summary_explanation = cls(
            citation=citation,
            text=text,
        )

        walkthrough_summary_explanation.additional_properties = d
        return walkthrough_summary_explanation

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
