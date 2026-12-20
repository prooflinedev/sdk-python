from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ClerkSamlConnectionDetail")


@_attrs_define
class ClerkSamlConnectionDetail:
    """Live SAML details returned by Clerk on `EnterpriseConnection.saml_connection`.

    Attributes:
        id (str):
        acs_url (None | str | Unset):
        active (bool | None | Unset):
        idp_entity_id (None | str | Unset):
        idp_metadata_url (None | str | Unset):
        idp_sso_url (None | str | Unset):
        sp_entity_id (None | str | Unset):
        sp_metadata_url (None | str | Unset):
    """

    id: str
    acs_url: None | str | Unset = UNSET
    active: bool | None | Unset = UNSET
    idp_entity_id: None | str | Unset = UNSET
    idp_metadata_url: None | str | Unset = UNSET
    idp_sso_url: None | str | Unset = UNSET
    sp_entity_id: None | str | Unset = UNSET
    sp_metadata_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        acs_url: None | str | Unset
        if isinstance(self.acs_url, Unset):
            acs_url = UNSET
        else:
            acs_url = self.acs_url

        active: bool | None | Unset
        if isinstance(self.active, Unset):
            active = UNSET
        else:
            active = self.active

        idp_entity_id: None | str | Unset
        if isinstance(self.idp_entity_id, Unset):
            idp_entity_id = UNSET
        else:
            idp_entity_id = self.idp_entity_id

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

        sp_entity_id: None | str | Unset
        if isinstance(self.sp_entity_id, Unset):
            sp_entity_id = UNSET
        else:
            sp_entity_id = self.sp_entity_id

        sp_metadata_url: None | str | Unset
        if isinstance(self.sp_metadata_url, Unset):
            sp_metadata_url = UNSET
        else:
            sp_metadata_url = self.sp_metadata_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if acs_url is not UNSET:
            field_dict["acs_url"] = acs_url
        if active is not UNSET:
            field_dict["active"] = active
        if idp_entity_id is not UNSET:
            field_dict["idp_entity_id"] = idp_entity_id
        if idp_metadata_url is not UNSET:
            field_dict["idp_metadata_url"] = idp_metadata_url
        if idp_sso_url is not UNSET:
            field_dict["idp_sso_url"] = idp_sso_url
        if sp_entity_id is not UNSET:
            field_dict["sp_entity_id"] = sp_entity_id
        if sp_metadata_url is not UNSET:
            field_dict["sp_metadata_url"] = sp_metadata_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_acs_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        acs_url = _parse_acs_url(d.pop("acs_url", UNSET))

        def _parse_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        active = _parse_active(d.pop("active", UNSET))

        def _parse_idp_entity_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idp_entity_id = _parse_idp_entity_id(d.pop("idp_entity_id", UNSET))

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

        def _parse_sp_entity_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sp_entity_id = _parse_sp_entity_id(d.pop("sp_entity_id", UNSET))

        def _parse_sp_metadata_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sp_metadata_url = _parse_sp_metadata_url(d.pop("sp_metadata_url", UNSET))

        clerk_saml_connection_detail = cls(
            id=id,
            acs_url=acs_url,
            active=active,
            idp_entity_id=idp_entity_id,
            idp_metadata_url=idp_metadata_url,
            idp_sso_url=idp_sso_url,
            sp_entity_id=sp_entity_id,
            sp_metadata_url=sp_metadata_url,
        )

        clerk_saml_connection_detail.additional_properties = d
        return clerk_saml_connection_detail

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
