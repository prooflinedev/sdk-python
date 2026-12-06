from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationMember")


@_attrs_define
class OrganizationMember:
    """One person who belongs to the organization.

    Attributes:
        login (str): The person's current login at the provider. Display only.
        provider (str): The source provider that owns the identity, such as `github`.
        provider_host (str): The provider's host, which tells one deployment of a provider from another.
        provider_object_id (str): The provider's stable identifier for the person. With `provider` and
             `provider_host` it identifies the member.
        role (Literal['administrator'] | Literal['member']): The role stored for a member of the organization.
        seat (bool): Whether the person holds a developer seat in this organization.
        avatar_url (None | str | Unset): The person's avatar, when the provider gave one. Display only.
        display_name (None | str | Unset): The person's display name, when the provider gave one. Display only.
    """

    login: str
    provider: str
    provider_host: str
    provider_object_id: str
    role: Literal["administrator"] | Literal["member"]
    seat: bool
    avatar_url: None | str | Unset = UNSET
    display_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        login = self.login

        provider = self.provider

        provider_host = self.provider_host

        provider_object_id = self.provider_object_id

        role: Literal["administrator"] | Literal["member"]
        role = self.role

        seat = self.seat

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "login": login,
                "provider": provider,
                "provider_host": provider_host,
                "provider_object_id": provider_object_id,
                "role": role,
                "seat": seat,
            }
        )
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url
        if display_name is not UNSET:
            field_dict["display_name"] = display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        login = d.pop("login")

        provider = d.pop("provider")

        provider_host = d.pop("provider_host")

        provider_object_id = d.pop("provider_object_id")

        def _parse_role(data: object) -> Literal["administrator"] | Literal["member"]:
            try:
                if not (type(data) is str and data == "administrator"):
                    raise TypeError()
                componentsschemas_organization_member_role_type_0 = cast(
                    Literal["administrator"], data
                )
                if componentsschemas_organization_member_role_type_0 != "administrator":
                    raise ValueError(
                        f"/components/schemas/OrganizationMemberRole_type_0 must match const 'administrator', got '{componentsschemas_organization_member_role_type_0}'"
                    )
                return componentsschemas_organization_member_role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "member"):
                raise TypeError()
            componentsschemas_organization_member_role_type_1 = cast(Literal["member"], data)
            if componentsschemas_organization_member_role_type_1 != "member":
                raise ValueError(
                    f"/components/schemas/OrganizationMemberRole_type_1 must match const 'member', got '{componentsschemas_organization_member_role_type_1}'"
                )
            return componentsschemas_organization_member_role_type_1

        role = _parse_role(d.pop("role"))

        seat = d.pop("seat")

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("display_name", UNSET))

        organization_member = cls(
            login=login,
            provider=provider,
            provider_host=provider_host,
            provider_object_id=provider_object_id,
            role=role,
            seat=seat,
            avatar_url=avatar_url,
            display_name=display_name,
        )

        organization_member.additional_properties = d
        return organization_member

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
