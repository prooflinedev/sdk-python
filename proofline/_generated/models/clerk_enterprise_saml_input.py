from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.clerk_saml_attribute_mapping import ClerkSamlAttributeMapping


T = TypeVar("T", bound="ClerkEnterpriseSamlInput")


@_attrs_define
class ClerkEnterpriseSamlInput:
    """SAML IdP metadata supplied by the organization owner.

    Attributes:
        allow_idp_initiated (bool | None | Unset):
        allow_subdomains (bool | None | Unset):
        attribute_mapping (ClerkSamlAttributeMapping | None | Unset):
        force_authn (bool | None | Unset):
        idp_certificates (list[str] | Unset):
        idp_entity_id (None | str | Unset):
        idp_metadata (None | str | Unset):
        idp_metadata_url (None | str | Unset):
        idp_sso_url (None | str | Unset):
    """

    allow_idp_initiated: bool | None | Unset = UNSET
    allow_subdomains: bool | None | Unset = UNSET
    attribute_mapping: ClerkSamlAttributeMapping | None | Unset = UNSET
    force_authn: bool | None | Unset = UNSET
    idp_certificates: list[str] | Unset = UNSET
    idp_entity_id: None | str | Unset = UNSET
    idp_metadata: None | str | Unset = UNSET
    idp_metadata_url: None | str | Unset = UNSET
    idp_sso_url: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.clerk_saml_attribute_mapping import ClerkSamlAttributeMapping  # noqa: PLC0415

        allow_idp_initiated: bool | None | Unset
        if isinstance(self.allow_idp_initiated, Unset):
            allow_idp_initiated = UNSET
        else:
            allow_idp_initiated = self.allow_idp_initiated

        allow_subdomains: bool | None | Unset
        if isinstance(self.allow_subdomains, Unset):
            allow_subdomains = UNSET
        else:
            allow_subdomains = self.allow_subdomains

        attribute_mapping: dict[str, Any] | None | Unset
        if isinstance(self.attribute_mapping, Unset):
            attribute_mapping = UNSET
        elif isinstance(self.attribute_mapping, ClerkSamlAttributeMapping):
            attribute_mapping = self.attribute_mapping.to_dict()
        else:
            attribute_mapping = self.attribute_mapping

        force_authn: bool | None | Unset
        if isinstance(self.force_authn, Unset):
            force_authn = UNSET
        else:
            force_authn = self.force_authn

        idp_certificates: list[str] | Unset = UNSET
        if not isinstance(self.idp_certificates, Unset):
            idp_certificates = self.idp_certificates

        idp_entity_id: None | str | Unset
        if isinstance(self.idp_entity_id, Unset):
            idp_entity_id = UNSET
        else:
            idp_entity_id = self.idp_entity_id

        idp_metadata: None | str | Unset
        if isinstance(self.idp_metadata, Unset):
            idp_metadata = UNSET
        else:
            idp_metadata = self.idp_metadata

        idp_metadata_url: None | str | Unset
        if isinstance(self.idp_metadata_url, Unset):
            idp_metadata_url = UNSET
        else:
            idp_metadata_url = self.idp_metadata_url

        idp_sso_url: None | str | Unset
        if isinstance(self.idp_sso_url, Unset):
            idp_sso_url = UNSET
        else:
            idp_sso_url = self.idp_sso_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if allow_idp_initiated is not UNSET:
            field_dict["allow_idp_initiated"] = allow_idp_initiated
        if allow_subdomains is not UNSET:
            field_dict["allow_subdomains"] = allow_subdomains
        if attribute_mapping is not UNSET:
            field_dict["attribute_mapping"] = attribute_mapping
        if force_authn is not UNSET:
            field_dict["force_authn"] = force_authn
        if idp_certificates is not UNSET:
            field_dict["idp_certificates"] = idp_certificates
        if idp_entity_id is not UNSET:
            field_dict["idp_entity_id"] = idp_entity_id
        if idp_metadata is not UNSET:
            field_dict["idp_metadata"] = idp_metadata
        if idp_metadata_url is not UNSET:
            field_dict["idp_metadata_url"] = idp_metadata_url
        if idp_sso_url is not UNSET:
            field_dict["idp_sso_url"] = idp_sso_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.clerk_saml_attribute_mapping import ClerkSamlAttributeMapping  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_allow_idp_initiated(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_idp_initiated = _parse_allow_idp_initiated(d.pop("allow_idp_initiated", UNSET))

        def _parse_allow_subdomains(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        allow_subdomains = _parse_allow_subdomains(d.pop("allow_subdomains", UNSET))

        def _parse_attribute_mapping(data: object) -> ClerkSamlAttributeMapping | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                attribute_mapping_type_0 = ClerkSamlAttributeMapping.from_dict(data)

                return attribute_mapping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ClerkSamlAttributeMapping | None | Unset, data)

        attribute_mapping = _parse_attribute_mapping(d.pop("attribute_mapping", UNSET))

        def _parse_force_authn(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        force_authn = _parse_force_authn(d.pop("force_authn", UNSET))

        idp_certificates = cast(list[str], d.pop("idp_certificates", UNSET))

        def _parse_idp_entity_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idp_entity_id = _parse_idp_entity_id(d.pop("idp_entity_id", UNSET))

        def _parse_idp_metadata(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idp_metadata = _parse_idp_metadata(d.pop("idp_metadata", UNSET))

        def _parse_idp_metadata_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idp_metadata_url = _parse_idp_metadata_url(d.pop("idp_metadata_url", UNSET))

        def _parse_idp_sso_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idp_sso_url = _parse_idp_sso_url(d.pop("idp_sso_url", UNSET))

        clerk_enterprise_saml_input = cls(
            allow_idp_initiated=allow_idp_initiated,
            allow_subdomains=allow_subdomains,
            attribute_mapping=attribute_mapping,
            force_authn=force_authn,
            idp_certificates=idp_certificates,
            idp_entity_id=idp_entity_id,
            idp_metadata=idp_metadata,
            idp_metadata_url=idp_metadata_url,
            idp_sso_url=idp_sso_url,
        )

        return clerk_enterprise_saml_input
