from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.scim_link_provider import ScimLinkProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoLink")


@_attrs_define
class SsoLink:
    """One person's active link to the organization's identity provider.

    Attributes:
        id (UUID):
        linked_at (datetime.datetime):
        provider (ScimLinkProvider): The provider of a linked account, as `users.scm_provider` stores it.
        provider_object_id (str): The provider's own ID for the linked account, as a decimal string.
        display_name (None | str | Unset): The person's display name, when known.
        github_login (None | str | Unset): GitHub login, when present.
        provider_host (None | str | Unset): The host of the linked account. Null only for a GitHub account whose
             host is not recorded.
        provider_login (None | str | Unset): The account's username on a provider other than GitHub, when this
             organization's roster has it.
    """

    id: UUID
    linked_at: datetime.datetime
    provider: ScimLinkProvider
    provider_object_id: str
    display_name: None | str | Unset = UNSET
    github_login: None | str | Unset = UNSET
    provider_host: None | str | Unset = UNSET
    provider_login: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        linked_at = self.linked_at.isoformat()

        provider = self.provider.value

        provider_object_id = self.provider_object_id

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        github_login: None | str | Unset
        if isinstance(self.github_login, Unset):
            github_login = UNSET
        else:
            github_login = self.github_login

        provider_host: None | str | Unset
        if isinstance(self.provider_host, Unset):
            provider_host = UNSET
        else:
            provider_host = self.provider_host

        provider_login: None | str | Unset
        if isinstance(self.provider_login, Unset):
            provider_login = UNSET
        else:
            provider_login = self.provider_login

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "linked_at": linked_at,
                "provider": provider,
                "provider_object_id": provider_object_id,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if github_login is not UNSET:
            field_dict["github_login"] = github_login
        if provider_host is not UNSET:
            field_dict["provider_host"] = provider_host
        if provider_login is not UNSET:
            field_dict["provider_login"] = provider_login

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        linked_at = datetime.datetime.fromisoformat(d.pop("linked_at"))

        provider = ScimLinkProvider(d.pop("provider"))

        provider_object_id = d.pop("provider_object_id")

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        def _parse_github_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_login = _parse_github_login(d.pop("github_login", UNSET))

        def _parse_provider_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_host = _parse_provider_host(d.pop("provider_host", UNSET))

        def _parse_provider_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_login = _parse_provider_login(d.pop("provider_login", UNSET))

        sso_link = cls(
            id=id,
            linked_at=linked_at,
            provider=provider,
            provider_object_id=provider_object_id,
            display_name=display_name,
            github_login=github_login,
            provider_host=provider_host,
            provider_login=provider_login,
        )

        sso_link.additional_properties = d
        return sso_link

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
