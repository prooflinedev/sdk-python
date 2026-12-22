from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.walkthrough_summary_part import WalkthroughSummaryPart
    from ..models.walkthrough_summary_scorecard import WalkthroughSummaryScorecard
    from ..models.walkthrough_summary_text import WalkthroughSummaryText


T = TypeVar("T", bound="WalkthroughSummary")


@_attrs_define
class WalkthroughSummary:
    """
    Attributes:
        parts (list[WalkthroughSummaryPart]):
        truncated (bool):
        purpose (None | Unset | WalkthroughSummaryText):
        purpose_quote (None | Unset | WalkthroughSummaryText): Verbatim text from the change title or description that
            the review stored with its opening.
        scorecard_explanation (None | Unset | WalkthroughSummaryScorecard): What lowers the change's code quality, with
            the most important findings first.
    """

    parts: list[WalkthroughSummaryPart]
    truncated: bool
    purpose: None | Unset | WalkthroughSummaryText = UNSET
    purpose_quote: None | Unset | WalkthroughSummaryText = UNSET
    scorecard_explanation: None | Unset | WalkthroughSummaryScorecard = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.walkthrough_summary_scorecard import WalkthroughSummaryScorecard  # noqa: PLC0415
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        parts = []
        for parts_item_data in self.parts:
            parts_item = parts_item_data.to_dict()
            parts.append(parts_item)

        truncated = self.truncated

        purpose: dict[str, Any] | None | Unset
        if isinstance(self.purpose, Unset):
            purpose = UNSET
        elif isinstance(self.purpose, WalkthroughSummaryText):
            purpose = self.purpose.to_dict()
        else:
            purpose = self.purpose

        purpose_quote: dict[str, Any] | None | Unset
        if isinstance(self.purpose_quote, Unset):
            purpose_quote = UNSET
        elif isinstance(self.purpose_quote, WalkthroughSummaryText):
            purpose_quote = self.purpose_quote.to_dict()
        else:
            purpose_quote = self.purpose_quote

        scorecard_explanation: dict[str, Any] | None | Unset
        if isinstance(self.scorecard_explanation, Unset):
            scorecard_explanation = UNSET
        elif isinstance(self.scorecard_explanation, WalkthroughSummaryScorecard):
            scorecard_explanation = self.scorecard_explanation.to_dict()
        else:
            scorecard_explanation = self.scorecard_explanation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "parts": parts,
                "truncated": truncated,
            }
        )
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if purpose_quote is not UNSET:
            field_dict["purpose_quote"] = purpose_quote
        if scorecard_explanation is not UNSET:
            field_dict["scorecard_explanation"] = scorecard_explanation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_summary_part import WalkthroughSummaryPart  # noqa: PLC0415
        from ..models.walkthrough_summary_scorecard import WalkthroughSummaryScorecard  # noqa: PLC0415
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        d = dict(src_dict)
        parts = []
        _parts = d.pop("parts")
        for parts_item_data in _parts:
            parts_item = WalkthroughSummaryPart.from_dict(parts_item_data)

            parts.append(parts_item)

        truncated = d.pop("truncated")

        def _parse_purpose(data: object) -> None | Unset | WalkthroughSummaryText:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                purpose_type_0 = WalkthroughSummaryText.from_dict(data)

                return purpose_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughSummaryText, data)

        purpose = _parse_purpose(d.pop("purpose", UNSET))

        def _parse_purpose_quote(data: object) -> None | Unset | WalkthroughSummaryText:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                purpose_quote_type_0 = WalkthroughSummaryText.from_dict(data)

                return purpose_quote_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughSummaryText, data)

        purpose_quote = _parse_purpose_quote(d.pop("purpose_quote", UNSET))

        def _parse_scorecard_explanation(
            data: object,
        ) -> None | Unset | WalkthroughSummaryScorecard:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                scorecard_explanation_type_0 = WalkthroughSummaryScorecard.from_dict(data)

                return scorecard_explanation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughSummaryScorecard, data)

        scorecard_explanation = _parse_scorecard_explanation(d.pop("scorecard_explanation", UNSET))

        walkthrough_summary = cls(
            parts=parts,
            truncated=truncated,
            purpose=purpose,
            purpose_quote=purpose_quote,
            scorecard_explanation=scorecard_explanation,
        )

        walkthrough_summary.additional_properties = d
        return walkthrough_summary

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
