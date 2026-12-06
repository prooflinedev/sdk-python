from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.grantee_kind import GranteeKind

T = TypeVar("T", bound="CustomRoleGrantee")


@_attrs_define
class CustomRoleGrantee:
    """A grantee's provider identity. `display_name` is not part of that identity.

    Attributes:
        display_name (str):
        kind (GranteeKind):
        provider (str):
        provider_host (str):
        provider_object_id (str):
    """

    display_name: str
    kind: GranteeKind
    provider: str
    provider_host: str
    provider_object_id: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        kind = self.kind.value

        provider = self.provider

        provider_host = self.provider_host

        provider_object_id = self.provider_object_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "display_name": display_name,
                "kind": kind,
                "provider": provider,
                "provider_host": provider_host,
                "provider_object_id": provider_object_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_name = d.pop("display_name")

        kind = GranteeKind(d.pop("kind"))

        provider = d.pop("provider")

        provider_host = d.pop("provider_host")

        provider_object_id = d.pop("provider_object_id")

        custom_role_grantee = cls(
            display_name=display_name,
            kind=kind,
            provider=provider,
            provider_host=provider_host,
            provider_object_id=provider_object_id,
        )

        custom_role_grantee.additional_properties = d
        return custom_role_grantee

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
