from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.scim_token_view import ScimTokenView


T = TypeVar("T", bound="CreatedScimToken")


@_attrs_define
class CreatedScimToken:
    """
    Attributes:
        base_url (str): The SCIM base URL the identity provider client is configured with.
        secret (str): Shown once. Only its SHA-256 hash is stored.
        token (ScimTokenView):
    """

    base_url: str
    secret: str
    token: ScimTokenView
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_url = self.base_url

        secret = self.secret

        token = self.token.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "base_url": base_url,
                "secret": secret,
                "token": token,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.scim_token_view import ScimTokenView  # noqa: PLC0415

        d = dict(src_dict)
        base_url = d.pop("base_url")

        secret = d.pop("secret")

        token = ScimTokenView.from_dict(d.pop("token"))

        created_scim_token = cls(
            base_url=base_url,
            secret=secret,
            token=token,
        )

        created_scim_token.additional_properties = d
        return created_scim_token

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
