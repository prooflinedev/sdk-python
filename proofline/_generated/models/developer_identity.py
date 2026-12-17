from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.developer_provider import DeveloperProvider
from ..types import UNSET, Unset

T = TypeVar("T", bound="DeveloperIdentity")


@_attrs_define
class DeveloperIdentity:
    """A developer's provider identity on the API.

    Attributes:
        provider (DeveloperProvider):
        provider_object_id (str): The provider's own ID for the user, as a decimal string.
        provider_host (None | str | Unset): The provider host the developer was recorded on, such as a
             self-managed host. Null only for a GitHub developer of an
             organization whose GitHub host is not recorded.
    """

    provider: DeveloperProvider
    provider_object_id: str
    provider_host: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        provider_object_id = self.provider_object_id

        provider_host: None | str | Unset
        if isinstance(self.provider_host, Unset):
            provider_host = UNSET
        else:
            provider_host = self.provider_host

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "provider_object_id": provider_object_id,
            }
        )
        if provider_host is not UNSET:
            field_dict["provider_host"] = provider_host

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = DeveloperProvider(d.pop("provider"))

        provider_object_id = d.pop("provider_object_id")

        def _parse_provider_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_host = _parse_provider_host(d.pop("provider_host", UNSET))

        developer_identity = cls(
            provider=provider,
            provider_object_id=provider_object_id,
            provider_host=provider_host,
        )

        return developer_identity
