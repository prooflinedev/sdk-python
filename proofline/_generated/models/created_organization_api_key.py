from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.organization_api_key import OrganizationApiKey


T = TypeVar("T", bound="CreatedOrganizationApiKey")


@_attrs_define
class CreatedOrganizationApiKey:
    """
    Attributes:
        secret (str): The new key's value, available in this response only.
        token (OrganizationApiKey): One organization API key, without its value.
    """

    secret: str
    token: OrganizationApiKey
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        secret = self.secret

        token = self.token.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "secret": secret,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.organization_api_key import OrganizationApiKey  # noqa: PLC0415

        d = dict(src_dict)
        secret = d.pop("secret")

        token = OrganizationApiKey.from_dict(d.pop("token"))

        created_organization_api_key = cls(
            secret=secret,
            token=token,
        )

        created_organization_api_key.additional_properties = d
        return created_organization_api_key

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
