from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.repository_override_group import RepositoryOverrideGroup
    from ..models.repository_override_item import RepositoryOverrideItem


T = TypeVar("T", bound="RepositoryConfigurationOverrides")


@_attrs_define
class RepositoryConfigurationOverrides:
    """
    Attributes:
        items (list[RepositoryOverrideGroup] | list[RepositoryOverrideItem]):
        next_cursor (None | str | Unset): Continue even after an empty page. Null means the traversal is complete.
    """

    items: list[RepositoryOverrideGroup] | list[RepositoryOverrideItem]
    next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        items: list[dict[str, Any]]
        if isinstance(self.items, list):
            items = []
            for componentsschemas_repository_override_items_type_0_item_data in self.items:
                componentsschemas_repository_override_items_type_0_item = (
                    componentsschemas_repository_override_items_type_0_item_data.to_dict()
                )
                items.append(componentsschemas_repository_override_items_type_0_item)

        else:
            items = []
            for componentsschemas_repository_override_items_type_1_item_data in self.items:
                componentsschemas_repository_override_items_type_1_item = (
                    componentsschemas_repository_override_items_type_1_item_data.to_dict()
                )
                items.append(componentsschemas_repository_override_items_type_1_item)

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
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_override_group import RepositoryOverrideGroup  # noqa: PLC0415
        from ..models.repository_override_item import RepositoryOverrideItem  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_items(
            data: object,
        ) -> list[RepositoryOverrideGroup] | list[RepositoryOverrideItem]:
            try:
                if not isinstance(data, list):
                    raise TypeError()
                componentsschemas_repository_override_items_type_0 = []
                _componentsschemas_repository_override_items_type_0 = data
                for (
                    componentsschemas_repository_override_items_type_0_item_data
                ) in _componentsschemas_repository_override_items_type_0:
                    componentsschemas_repository_override_items_type_0_item = (
                        RepositoryOverrideGroup.from_dict(
                            componentsschemas_repository_override_items_type_0_item_data
                        )
                    )

                    componentsschemas_repository_override_items_type_0.append(
                        componentsschemas_repository_override_items_type_0_item
                    )

                return componentsschemas_repository_override_items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, list):
                raise TypeError()
            componentsschemas_repository_override_items_type_1 = []
            _componentsschemas_repository_override_items_type_1 = data
            for (
                componentsschemas_repository_override_items_type_1_item_data
            ) in _componentsschemas_repository_override_items_type_1:
                componentsschemas_repository_override_items_type_1_item = (
                    RepositoryOverrideItem.from_dict(
                        componentsschemas_repository_override_items_type_1_item_data
                    )
                )

                componentsschemas_repository_override_items_type_1.append(
                    componentsschemas_repository_override_items_type_1_item
                )

            return componentsschemas_repository_override_items_type_1

        items = _parse_items(d.pop("items"))

        def _parse_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_cursor = _parse_next_cursor(d.pop("next_cursor", UNSET))

        repository_configuration_overrides = cls(
            items=items,
            next_cursor=next_cursor,
        )

        repository_configuration_overrides.additional_properties = d
        return repository_configuration_overrides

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
