from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClerkEnterpriseOidcInput")


@_attrs_define
class ClerkEnterpriseOidcInput:
    """OIDC IdP metadata supplied by the organization owner.
    `client_secret` goes to Clerk only and is never stored or logged.

       Attributes:
           client_id (str):
           auth_url (None | str | Unset):
           client_secret (None | str | Unset):
           discovery_url (None | str | Unset):
           requires_pkce (bool | None | Unset):
           token_url (None | str | Unset):
           user_info_url (None | str | Unset):
    """

    client_id: str
    auth_url: None | str | Unset = UNSET
    client_secret: None | str | Unset = UNSET
    discovery_url: None | str | Unset = UNSET
    requires_pkce: bool | None | Unset = UNSET
    token_url: None | str | Unset = UNSET
    user_info_url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        auth_url: None | str | Unset
        if isinstance(self.auth_url, Unset):
            auth_url = UNSET
        else:
            auth_url = self.auth_url

        client_secret: None | str | Unset
        if isinstance(self.client_secret, Unset):
            client_secret = UNSET
        else:
            client_secret = self.client_secret

        discovery_url: None | str | Unset
        if isinstance(self.discovery_url, Unset):
            discovery_url = UNSET
        else:
            discovery_url = self.discovery_url

        requires_pkce: bool | None | Unset
        if isinstance(self.requires_pkce, Unset):
            requires_pkce = UNSET
        else:
            requires_pkce = self.requires_pkce

        token_url: None | str | Unset
        if isinstance(self.token_url, Unset):
            token_url = UNSET
        else:
            token_url = self.token_url

        user_info_url: None | str | Unset
        if isinstance(self.user_info_url, Unset):
            user_info_url = UNSET
        else:
            user_info_url = self.user_info_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "client_id": client_id,
            }
        )
        if auth_url is not UNSET:
            field_dict["auth_url"] = auth_url
        if client_secret is not UNSET:
            field_dict["client_secret"] = client_secret
        if discovery_url is not UNSET:
            field_dict["discovery_url"] = discovery_url
        if requires_pkce is not UNSET:
            field_dict["requires_pkce"] = requires_pkce
        if token_url is not UNSET:
            field_dict["token_url"] = token_url
        if user_info_url is not UNSET:
            field_dict["user_info_url"] = user_info_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        def _parse_auth_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        auth_url = _parse_auth_url(d.pop("auth_url", UNSET))

        def _parse_client_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_secret = _parse_client_secret(d.pop("client_secret", UNSET))

        def _parse_discovery_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discovery_url = _parse_discovery_url(d.pop("discovery_url", UNSET))

        def _parse_requires_pkce(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        requires_pkce = _parse_requires_pkce(d.pop("requires_pkce", UNSET))

        def _parse_token_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        token_url = _parse_token_url(d.pop("token_url", UNSET))

        def _parse_user_info_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        user_info_url = _parse_user_info_url(d.pop("user_info_url", UNSET))

        clerk_enterprise_oidc_input = cls(
            client_id=client_id,
            auth_url=auth_url,
            client_secret=client_secret,
            discovery_url=discovery_url,
            requires_pkce=requires_pkce,
            token_url=token_url,
            user_info_url=user_info_url,
        )

        return clerk_enterprise_oidc_input
