from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.repository_list_item_overrides import RepositoryListItemOverrides


T = TypeVar("T", bound="RepositoryListItem")


@_attrs_define
class RepositoryListItem:
    """
    Attributes:
        enabled (bool):
        file_overrides_known (bool): False while the default branch's configuration has no usable observation.
        full_name (str):
        overrides (RepositoryListItemOverrides): Repository override by setting key. A current file value takes
            precedence.
        repository_id (UUID):
    """

    enabled: bool
    file_overrides_known: bool
    full_name: str
    overrides: RepositoryListItemOverrides
    repository_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        file_overrides_known = self.file_overrides_known

        full_name = self.full_name

        overrides = self.overrides.to_dict()

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "file_overrides_known": file_overrides_known,
                "full_name": full_name,
                "overrides": overrides,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_list_item_overrides import RepositoryListItemOverrides  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        file_overrides_known = d.pop("file_overrides_known")

        full_name = d.pop("full_name")

        overrides = RepositoryListItemOverrides.from_dict(d.pop("overrides"))

        repository_id = UUID(d.pop("repository_id"))

        repository_list_item = cls(
            enabled=enabled,
            file_overrides_known=file_overrides_known,
            full_name=full_name,
            overrides=overrides,
            repository_id=repository_id,
        )

        repository_list_item.additional_properties = d
        return repository_list_item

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
