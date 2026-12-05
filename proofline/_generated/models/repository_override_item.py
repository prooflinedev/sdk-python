from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.repository_override_source import RepositoryOverrideSource

T = TypeVar("T", bound="RepositoryOverrideItem")


@_attrs_define
class RepositoryOverrideItem:
    """
    Attributes:
        full_name (str):
        repository_id (UUID):
        source (RepositoryOverrideSource):
    """

    full_name: str
    repository_id: UUID
    source: RepositoryOverrideSource
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_name = self.full_name

        repository_id = str(self.repository_id)

        source = self.source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "full_name": full_name,
                "repository_id": repository_id,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        full_name = d.pop("full_name")

        repository_id = UUID(d.pop("repository_id"))

        source = RepositoryOverrideSource(d.pop("source"))

        repository_override_item = cls(
            full_name=full_name,
            repository_id=repository_id,
            source=source,
        )

        repository_override_item.additional_properties = d
        return repository_override_item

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
