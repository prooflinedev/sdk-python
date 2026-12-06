from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_account_key_metadata import ServiceAccountKeyMetadata
    from ..models.service_account_repository_access import ServiceAccountRepositoryAccess


T = TypeVar("T", bound="ServiceAccountInventoryItem")


@_attrs_define
class ServiceAccountInventoryItem:
    """
    Attributes:
        enabled (bool):
        id (UUID):
        keys (list[ServiceAccountKeyMetadata]):
        name (str):
        repository_grants (list[ServiceAccountRepositoryAccess]):
    """

    enabled: bool
    id: UUID
    keys: list[ServiceAccountKeyMetadata]
    name: str
    repository_grants: list[ServiceAccountRepositoryAccess]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        id = str(self.id)

        keys = []
        for keys_item_data in self.keys:
            keys_item = keys_item_data.to_dict()
            keys.append(keys_item)

        name = self.name

        repository_grants = []
        for repository_grants_item_data in self.repository_grants:
            repository_grants_item = repository_grants_item_data.to_dict()
            repository_grants.append(repository_grants_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "enabled": enabled,
                "id": id,
                "keys": keys,
                "name": name,
                "repository_grants": repository_grants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_account_key_metadata import ServiceAccountKeyMetadata  # noqa: PLC0415
        from ..models.service_account_repository_access import ServiceAccountRepositoryAccess  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        id = UUID(d.pop("id"))

        keys = []
        _keys = d.pop("keys")
        for keys_item_data in _keys:
            keys_item = ServiceAccountKeyMetadata.from_dict(keys_item_data)

            keys.append(keys_item)

        name = d.pop("name")

        repository_grants = []
        _repository_grants = d.pop("repository_grants")
        for repository_grants_item_data in _repository_grants:
            repository_grants_item = ServiceAccountRepositoryAccess.from_dict(
                repository_grants_item_data
            )

            repository_grants.append(repository_grants_item)

        service_account_inventory_item = cls(
            enabled=enabled,
            id=id,
            keys=keys,
            name=name,
            repository_grants=repository_grants,
        )

        service_account_inventory_item.additional_properties = d
        return service_account_inventory_item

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
