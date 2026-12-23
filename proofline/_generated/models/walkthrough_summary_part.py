from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.walkthrough_summary_explanation import WalkthroughSummaryExplanation
    from ..models.walkthrough_summary_text import WalkthroughSummaryText


T = TypeVar("T", bound="WalkthroughSummaryPart")


@_attrs_define
class WalkthroughSummaryPart:
    """
    Attributes:
        explanation (list[WalkthroughSummaryExplanation]):
        number (int):
        description (None | Unset | WalkthroughSummaryText):
        title (None | Unset | WalkthroughSummaryText):
    """

    explanation: list[WalkthroughSummaryExplanation]
    number: int
    description: None | Unset | WalkthroughSummaryText = UNSET
    title: None | Unset | WalkthroughSummaryText = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        explanation = []
        for explanation_item_data in self.explanation:
            explanation_item = explanation_item_data.to_dict()
            explanation.append(explanation_item)

        number = self.number

        description: dict[str, Any] | None | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        elif isinstance(self.description, WalkthroughSummaryText):
            description = self.description.to_dict()
        else:
            description = self.description

        title: dict[str, Any] | None | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        elif isinstance(self.title, WalkthroughSummaryText):
            title = self.title.to_dict()
        else:
            title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "explanation": explanation,
                "number": number,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.walkthrough_summary_explanation import WalkthroughSummaryExplanation  # noqa: PLC0415
        from ..models.walkthrough_summary_text import WalkthroughSummaryText  # noqa: PLC0415

        d = dict(src_dict)
        explanation = []
        _explanation = d.pop("explanation")
        for explanation_item_data in _explanation:
            explanation_item = WalkthroughSummaryExplanation.from_dict(explanation_item_data)

            explanation.append(explanation_item)

        number = d.pop("number")

        def _parse_description(data: object) -> None | Unset | WalkthroughSummaryText:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                description_type_0 = WalkthroughSummaryText.from_dict(data)

                return description_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughSummaryText, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_title(data: object) -> None | Unset | WalkthroughSummaryText:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                title_type_0 = WalkthroughSummaryText.from_dict(data)

                return title_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughSummaryText, data)

        title = _parse_title(d.pop("title", UNSET))

        walkthrough_summary_part = cls(
            explanation=explanation,
            number=number,
            description=description,
            title=title,
        )

        walkthrough_summary_part.additional_properties = d
        return walkthrough_summary_part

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
