from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.enterprise_rule import EnterpriseRule


T = TypeVar("T", bound="InheritedRulePage")


@_attrs_define
class InheritedRulePage:
    """
    Attributes:
        items (list[EnterpriseRule]):
        enterprise_name (None | str | Unset): Display name of the currently linked enterprise, including when it has no
            rules.
             Null when the organization has no accepted link.
        next_cursor (None | str | Unset):
    """

    items: list[EnterpriseRule]
    enterprise_name: None | str | Unset = UNSET
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        enterprise_name: None | str | Unset
        if isinstance(self.enterprise_name, Unset):
            enterprise_name = UNSET
        else:
            enterprise_name = self.enterprise_name

        next_cursor: None | str | Unset
        if isinstance(self.next_cursor, Unset):
            next_cursor = UNSET
        else:
            next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "items": items,
            }
        )
        if enterprise_name is not UNSET:
            field_dict["enterprise_name"] = enterprise_name
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.enterprise_rule import EnterpriseRule  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = EnterpriseRule.from_dict(items_item_data)

            items.append(items_item)

        def _parse_enterprise_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        enterprise_name = _parse_enterprise_name(d.pop("enterprise_name", UNSET))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        inherited_rule_page = cls(
            items=items,
            enterprise_name=enterprise_name,
            next_cursor=next_cursor,
        )

        inherited_rule_page.additional_properties = d
        return inherited_rule_page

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
