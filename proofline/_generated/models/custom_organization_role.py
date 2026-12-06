from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_permission import OrganizationPermission
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.custom_organization_role_grant import CustomOrganizationRoleGrant


T = TypeVar("T", bound="CustomOrganizationRole")


@_attrs_define
class CustomOrganizationRole:
    """
    Attributes:
        archived (bool):
        display_name (str):
        grants (list[CustomOrganizationRoleGrant]): Up to 20 unrevoked grants, users before teams and subject IDs in
            ascending order.
        id (UUID):
        key (str):
        permissions (list[OrganizationPermission]):
        grants_next_cursor (None | str | Unset): Pass as `cursor` to continue only this role's grants. Null on the last
            grant page.
    """

    archived: bool
    display_name: str
    grants: list[CustomOrganizationRoleGrant]
    id: UUID
    key: str
    permissions: list[OrganizationPermission]
    grants_next_cursor: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        archived = self.archived

        display_name = self.display_name

        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        id = str(self.id)

        key = self.key

        permissions = []
        for permissions_item_data in self.permissions:
            permissions_item = permissions_item_data.value
            permissions.append(permissions_item)

        grants_next_cursor: None | str | Unset
        if isinstance(self.grants_next_cursor, Unset):
            grants_next_cursor = UNSET
        else:
            grants_next_cursor = self.grants_next_cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "archived": archived,
                "display_name": display_name,
                "grants": grants,
                "id": id,
                "key": key,
                "permissions": permissions,
            }
        )
        if grants_next_cursor is not UNSET:
            field_dict["grants_next_cursor"] = grants_next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_organization_role_grant import CustomOrganizationRoleGrant  # noqa: PLC0415

        d = dict(src_dict)
        archived = d.pop("archived")

        display_name = d.pop("display_name")

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = CustomOrganizationRoleGrant.from_dict(grants_item_data)

            grants.append(grants_item)

        id = UUID(d.pop("id"))

        key = d.pop("key")

        permissions = []
        _permissions = d.pop("permissions")
        for permissions_item_data in _permissions:
            permissions_item = OrganizationPermission(permissions_item_data)

            permissions.append(permissions_item)

        def _parse_grants_next_cursor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grants_next_cursor = _parse_grants_next_cursor(d.pop("grants_next_cursor", UNSET))

        custom_organization_role = cls(
            archived=archived,
            display_name=display_name,
            grants=grants,
            id=id,
            key=key,
            permissions=permissions,
            grants_next_cursor=grants_next_cursor,
        )

        custom_organization_role.additional_properties = d
        return custom_organization_role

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
