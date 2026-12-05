from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationSource")


@_attrs_define
class OrganizationSource:
    """An organization's source provider and host. A row recorded before
    provider identity reads as GitHub on the deployment's configured host.

       Attributes:
           host (str): The provider's web host, with a port when it has one.
           provider (str): The recorded source provider, such as `github` or `gitlab`.
           namespace_url (None | str | Unset): The namespace's page on that host. Absent when the host or the
                namespace path gives no safe web address.
    """

    host: str
    provider: str
    namespace_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host = self.host

        provider = self.provider

        namespace_url: None | str | Unset
        if isinstance(self.namespace_url, Unset):
            namespace_url = UNSET
        else:
            namespace_url = self.namespace_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "host": host,
                "provider": provider,
            }
        )
        if namespace_url is not UNSET:
            field_dict["namespace_url"] = namespace_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        host = d.pop("host")

        provider = d.pop("provider")

        def _parse_namespace_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        namespace_url = _parse_namespace_url(d.pop("namespace_url", UNSET))

        organization_source = cls(
            host=host,
            provider=provider,
            namespace_url=namespace_url,
        )

        organization_source.additional_properties = d
        return organization_source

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
