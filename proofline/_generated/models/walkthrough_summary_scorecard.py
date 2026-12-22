from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.walkthrough_summary_finding import WalkthroughSummaryFinding
    from ..models.walkthrough_summary_text import WalkthroughSummaryText


T = TypeVar("T", bound="WalkthroughSummaryScorecard")


@_attrs_define
class WalkthroughSummaryScorecard:
    """
    Attributes:
        findings (list[WalkthroughSummaryFinding]):
        text (WalkthroughSummaryText):
    """

    findings: list[WalkthroughSummaryFinding]
    text: WalkthroughSummaryText
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        findings = []
        for findings_item_data in self.findings:
            findings_item = findings_item_data.to_dict()
            findings.append(findings_item)

        text = self.text.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "findings": findings,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_summary_finding import WalkthroughSummaryFinding  # noqa: PLC0415
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        d = dict(src_dict)
        findings = []
        _findings = d.pop("findings")
        for findings_item_data in _findings:
            findings_item = WalkthroughSummaryFinding.from_dict(findings_item_data)

            findings.append(findings_item)

        text = WalkthroughSummaryText.from_dict(d.pop("text"))

        walkthrough_summary_scorecard = cls(
            findings=findings,
            text=text,
        )

        walkthrough_summary_scorecard.additional_properties = d
        return walkthrough_summary_scorecard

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
