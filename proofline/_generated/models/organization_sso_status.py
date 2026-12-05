from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationSsoStatus")


@_attrs_define
class OrganizationSsoStatus:
    """
    Attributes:
        configured (bool):
        required (bool): Members must present a live single sign-on assertion.
        provider_display_name (None | str | Unset): The administrator's display name for the provider. Null before
            setup.
    """

    configured: bool
    required: bool
    provider_display_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        configured = self.configured

        required = self.required

        provider_display_name: None | str | Unset
        if isinstance(self.provider_display_name, Unset):
            provider_display_name = UNSET
        else:
            provider_display_name = self.provider_display_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "configured": configured,
                "required": required,
            }
        )
        if provider_display_name is not UNSET:
            field_dict["provider_display_name"] = provider_display_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        configured = d.pop("configured")

        required = d.pop("required")

        def _parse_provider_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_display_name = _parse_provider_display_name(d.pop("provider_display_name", UNSET))

        organization_sso_status = cls(
            configured=configured,
            required=required,
            provider_display_name=provider_display_name,
        )

        organization_sso_status.additional_properties = d
        return organization_sso_status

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
