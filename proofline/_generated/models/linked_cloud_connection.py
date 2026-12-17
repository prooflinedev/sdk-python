from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.cloud_connection_provider import CloudConnectionProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="LinkedCloudConnection")


@_attrs_define
class LinkedCloudConnection:
    """
    Attributes:
        account_id (str): AWS account ID, GCP project ID, or Azure subscription UUID.
        id (UUID):
        provider (CloudConnectionProvider):
        status (str):
        display_name (None | str | Unset):
    """

    account_id: str
    id: UUID
    provider: CloudConnectionProvider
    status: str
    display_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        id = str(self.id)

        provider = self.provider.value

        status = self.status

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "id": id,
                "provider": provider,
                "status": status,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("account_id")

        id = UUID(d.pop("id"))

        provider = CloudConnectionProvider(d.pop("provider"))

        status = d.pop("status")

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        linked_cloud_connection = cls(
            account_id=account_id,
            id=id,
            provider=provider,
            status=status,
            display_name=display_name,
        )

        linked_cloud_connection.additional_properties = d
        return linked_cloud_connection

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
