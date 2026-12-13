from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.custom_role_grantee import CustomRoleGrantee


T = TypeVar("T", bound="CustomOrganizationRoleGrant")


@_attrs_define
class CustomOrganizationRoleGrant:
    """
    Attributes:
        active (bool): The unrevoked grant's grantee remains active in the source directory.
        grantee (CustomRoleGrantee): A grantee's provider identity. `display_name` is not part of that identity.
        id (UUID):
    """

    active: bool
    grantee: CustomRoleGrantee
    id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        grantee = self.grantee.to_dict()

        id = str(self.id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "grantee": grantee,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_role_grantee import CustomRoleGrantee  # noqa: PLC0415

        d = dict(src_dict)
        active = d.pop("active")

        grantee = CustomRoleGrantee.from_dict(d.pop("grantee"))

        id = UUID(d.pop("id"))

        custom_organization_role_grant = cls(
            active=active,
            grantee=grantee,
            id=id,
        )

        custom_organization_role_grant.additional_properties = d
        return custom_organization_role_grant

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
