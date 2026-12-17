from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.learning_item import LearningItem


T = TypeVar("T", bound="LearningPage")


@_attrs_define
class LearningPage:
    """
    Attributes:
        items (list[LearningItem]):
        next_cursor (None | str | Unset): Pass as cursor for the next page. Null on the last page.
        reviews_read_review_md (bool | Unset): Whether this organization's reviews read `REVIEW.md`. False when
             guideline files are set to `IGNORE`. An approval still requests a
             change, but reviews apply the rule only once guideline reads are on. Default: False.
    """

    items: list[LearningItem]
    next_cursor: None | str | Unset = UNSET
    reviews_read_review_md: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        reviews_read_review_md = self.reviews_read_review_md

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor
        if reviews_read_review_md is not UNSET:
            field_dict["reviews_read_review_md"] = reviews_read_review_md

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.learning_item import LearningItem  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = LearningItem.from_dict(items_item_data)

            items.append(items_item)

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        reviews_read_review_md = d.pop("reviews_read_review_md", UNSET)

        learning_page = cls(
            items=items,
            next_cursor=next_cursor,
            reviews_read_review_md=reviews_read_review_md,
        )

        learning_page.additional_properties = d
        return learning_page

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
