from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.enterprise_protocol import EnterpriseProtocol
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.clerk_oauth_config_detail import ClerkOauthConfigDetail
    from ..models.clerk_saml_connection_detail import ClerkSamlConnectionDetail


T = TypeVar("T", bound="ClerkEnterpriseConnectionView")


@_attrs_define
class ClerkEnterpriseConnectionView:
    """Current Clerk enterprise connection binding enriched with Clerk's live state.

    Attributes:
        active (bool): Live `active` flag returned by Clerk's Backend API.
        clerk_connection_id (str):
        clerk_issuer (str):
        clerk_organization_linked (bool): Whether Clerk links the connection to this organization's Clerk
             Organization. An unlinked connection serves no sign-in for it.
        created_at (datetime.datetime):
        domains (list[str]):
        id (UUID):
        name (str):
        organization_id (UUID):
        protocol (EnterpriseProtocol): Protocol recorded on a Proofline enterprise connection binding.
        provider (str):
        sign_in_enabled (bool): Whether the connection can serve this organization's sign-in: Clerk
             reports it ready and links it to this organization's Clerk Organization.
        version (int):
        oidc (ClerkOauthConfigDetail | None | Unset):
        saml (ClerkSamlConnectionDetail | None | Unset):
    """

    active: bool
    clerk_connection_id: str
    clerk_issuer: str
    clerk_organization_linked: bool
    created_at: datetime.datetime
    domains: list[str]
    id: UUID
    name: str
    organization_id: UUID
    protocol: EnterpriseProtocol
    provider: str
    sign_in_enabled: bool
    version: int
    oidc: ClerkOauthConfigDetail | None | Unset = UNSET
    saml: ClerkSamlConnectionDetail | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.clerk_oauth_config_detail import ClerkOauthConfigDetail  # noqa: PLC0415
        from ..models.clerk_saml_connection_detail import ClerkSamlConnectionDetail  # noqa: PLC0415

        active = self.active

        clerk_connection_id = self.clerk_connection_id

        clerk_issuer = self.clerk_issuer

        clerk_organization_linked = self.clerk_organization_linked

        created_at = self.created_at.isoformat()

        domains = self.domains

        id = str(self.id)

        name = self.name

        organization_id = str(self.organization_id)

        protocol = self.protocol.value

        provider = self.provider

        sign_in_enabled = self.sign_in_enabled

        version = self.version

        oidc: dict[str, Any] | None | Unset
        if isinstance(self.oidc, Unset):
            oidc = UNSET
        elif isinstance(self.oidc, ClerkOauthConfigDetail):
            oidc = self.oidc.to_dict()
        else:
            oidc = self.oidc

        saml: dict[str, Any] | None | Unset
        if isinstance(self.saml, Unset):
            saml = UNSET
        elif isinstance(self.saml, ClerkSamlConnectionDetail):
            saml = self.saml.to_dict()
        else:
            saml = self.saml

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "clerk_connection_id": clerk_connection_id,
                "clerk_issuer": clerk_issuer,
                "clerk_organization_linked": clerk_organization_linked,
                "created_at": created_at,
                "domains": domains,
                "id": id,
                "name": name,
                "organization_id": organization_id,
                "protocol": protocol,
                "provider": provider,
                "sign_in_enabled": sign_in_enabled,
                "version": version,
            }
        )
        if oidc is not UNSET:
            field_dict["oidc"] = oidc
        if saml is not UNSET:
            field_dict["saml"] = saml

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clerk_oauth_config_detail import ClerkOauthConfigDetail  # noqa: PLC0415
        from ..models.clerk_saml_connection_detail import ClerkSamlConnectionDetail  # noqa: PLC0415

        d = dict(src_dict)
        active = d.pop("active")

        clerk_connection_id = d.pop("clerk_connection_id")

        clerk_issuer = d.pop("clerk_issuer")

        clerk_organization_linked = d.pop("clerk_organization_linked")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        domains = cast(list[str], d.pop("domains"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        organization_id = UUID(d.pop("organization_id"))

        protocol = EnterpriseProtocol(d.pop("protocol"))

        provider = d.pop("provider")

        sign_in_enabled = d.pop("sign_in_enabled")

        version = d.pop("version")

        def _parse_oidc(data: object) -> ClerkOauthConfigDetail | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oidc_type_0 = ClerkOauthConfigDetail.from_dict(data)

                return oidc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClerkOauthConfigDetail | None | Unset, data)

        oidc = _parse_oidc(d.pop("oidc", UNSET))

        def _parse_saml(data: object) -> ClerkSamlConnectionDetail | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                saml_type_0 = ClerkSamlConnectionDetail.from_dict(data)

                return saml_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClerkSamlConnectionDetail | None | Unset, data)

        saml = _parse_saml(d.pop("saml", UNSET))

        clerk_enterprise_connection_view = cls(
            active=active,
            clerk_connection_id=clerk_connection_id,
            clerk_issuer=clerk_issuer,
            clerk_organization_linked=clerk_organization_linked,
            created_at=created_at,
            domains=domains,
            id=id,
            name=name,
            organization_id=organization_id,
            protocol=protocol,
            provider=provider,
            sign_in_enabled=sign_in_enabled,
            version=version,
            oidc=oidc,
            saml=saml,
        )

        clerk_enterprise_connection_view.additional_properties = d
        return clerk_enterprise_connection_view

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
