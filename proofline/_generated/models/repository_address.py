from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RepositoryAddress")


@_attrs_define
class RepositoryAddress:
    """
    Attributes:
        full_name (str): The current namespace and project name, including all subgroup segments.
        host (str):
        object_id (str): The opaque stable ID assigned by this provider on this host.
        permalink (str): Relative Proofline URL using the organization and repository UUIDs.
        provider (str):
        repository_id (UUID):
        provider_url (None | str | Unset): The current repository on the source provider, when it has a web destination.
    """

    full_name: str
    host: str
    object_id: str
    permalink: str
    provider: str
    repository_id: UUID
    provider_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_name = self.full_name

        host = self.host

        object_id = self.object_id

        permalink = self.permalink

        provider = self.provider

        repository_id = str(self.repository_id)

        provider_url: None | str | Unset
        if isinstance(self.provider_url, Unset):
            provider_url = UNSET
        else:
            provider_url = self.provider_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "full_name": full_name,
                "host": host,
                "object_id": object_id,
                "permalink": permalink,
                "provider": provider,
                "repository_id": repository_id,
            }
        )
        if provider_url is not UNSET:
            field_dict["provider_url"] = provider_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        full_name = d.pop("full_name")

        host = d.pop("host")

        object_id = d.pop("object_id")

        permalink = d.pop("permalink")

        provider = d.pop("provider")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_provider_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_url = _parse_provider_url(d.pop("provider_url", UNSET))

        repository_address = cls(
            full_name=full_name,
            host=host,
            object_id=object_id,
            permalink=permalink,
            provider=provider,
            repository_id=repository_id,
            provider_url=provider_url,
        )

        repository_address.additional_properties = d
        return repository_address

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
