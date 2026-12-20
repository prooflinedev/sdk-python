from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.enterprise_provider import EnterpriseProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.clerk_enterprise_oidc_input import ClerkEnterpriseOidcInput
    from ..models.clerk_enterprise_saml_input import ClerkEnterpriseSamlInput


T = TypeVar("T", bound="CreateClerkEnterpriseConnection")


@_attrs_define
class CreateClerkEnterpriseConnection:
    """Request body for `POST /v2/orgs/{org_id}/sso/enterprise-connection`.
    Rejects unknown fields so a caller cannot supply a Clerk connection ID or
    Clerk Organization ID to bind.

       Attributes:
           domains (list[str]):
           expected_version (int): Current binding version the owner read (`0` before the first binding).
           name (str):
           provider (EnterpriseProvider): Clerk enterprise connection provider values documented by Clerk BAPI
               `2026-08-20`.
           active (bool | None | Unset):
           idempotency_key (None | str | Unset): Optional caller-supplied idempotency key so retries converge on one
               binding.
           oidc (ClerkEnterpriseOidcInput | None | Unset):
           saml (ClerkEnterpriseSamlInput | None | Unset):
    """

    domains: list[str]
    expected_version: int
    name: str
    provider: EnterpriseProvider
    active: bool | None | Unset = UNSET
    idempotency_key: None | str | Unset = UNSET
    oidc: ClerkEnterpriseOidcInput | None | Unset = UNSET
    saml: ClerkEnterpriseSamlInput | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.clerk_enterprise_oidc_input import ClerkEnterpriseOidcInput  # noqa: PLC0415
        from ..models.clerk_enterprise_saml_input import ClerkEnterpriseSamlInput  # noqa: PLC0415

        domains = self.domains

        expected_version = self.expected_version

        name = self.name

        provider = self.provider.value

        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        idempotency_key: None | str | Unset
        if isinstance(self.idempotency_key, Unset):
            idempotency_key = UNSET
        else:
            idempotency_key = self.idempotency_key

        oidc: dict[str, Any] | None | Unset
        if isinstance(self.oidc, Unset):
            oidc = UNSET
        elif isinstance(self.oidc, ClerkEnterpriseOidcInput):
            oidc = self.oidc.to_dict()
        else:
            oidc = self.oidc

        saml: dict[str, Any] | None | Unset
        if isinstance(self.saml, Unset):
            saml = UNSET
        elif isinstance(self.saml, ClerkEnterpriseSamlInput):
            saml = self.saml.to_dict()
        else:
            saml = self.saml

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "domains": domains,
                "expected_version": expected_version,
                "name": name,
                "provider": provider,
            }
        )
        if active is not UNSET:
            field_dict["active"] = active
        if idempotency_key is not UNSET:
            field_dict["idempotency_key"] = idempotency_key
        if oidc is not UNSET:
            field_dict["oidc"] = oidc
        if saml is not UNSET:
            field_dict["saml"] = saml

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clerk_enterprise_oidc_input import ClerkEnterpriseOidcInput  # noqa: PLC0415
        from ..models.clerk_enterprise_saml_input import ClerkEnterpriseSamlInput  # noqa: PLC0415

        d = dict(src_dict)
        domains = cast(list[str], d.pop("domains"))

        expected_version = d.pop("expected_version")

        name = d.pop("name")

        provider = EnterpriseProvider(d.pop("provider"))

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_idempotency_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idempotency_key = _parse_idempotency_key(d.pop("idempotency_key", UNSET))

        def _parse_oidc(data: object) -> ClerkEnterpriseOidcInput | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                oidc_type_0 = ClerkEnterpriseOidcInput.from_dict(data)

                return oidc_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClerkEnterpriseOidcInput | None | Unset, data)

        oidc = _parse_oidc(d.pop("oidc", UNSET))

        def _parse_saml(data: object) -> ClerkEnterpriseSamlInput | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                saml_type_0 = ClerkEnterpriseSamlInput.from_dict(data)

                return saml_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClerkEnterpriseSamlInput | None | Unset, data)

        saml = _parse_saml(d.pop("saml", UNSET))

        create_clerk_enterprise_connection = cls(
            domains=domains,
            expected_version=expected_version,
            name=name,
            provider=provider,
            active=active,
            idempotency_key=idempotency_key,
            oidc=oidc,
            saml=saml,
        )

        return create_clerk_enterprise_connection
