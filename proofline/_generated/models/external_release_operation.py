from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExternalReleaseOperation")


@_attrs_define
class ExternalReleaseOperation:
    """The external operation and the publisher connection that attested its members.

    Attributes:
        installation_id (int):
        operation_id (str):
        provider_host (str):
        publisher_host (str):
        publisher_id (int):
    """

    installation_id: int
    operation_id: str
    provider_host: str
    publisher_host: str
    publisher_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        installation_id = self.installation_id

        operation_id = self.operation_id

        provider_host = self.provider_host

        publisher_host = self.publisher_host

        publisher_id = self.publisher_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "installation_id": installation_id,
                "operation_id": operation_id,
                "provider_host": provider_host,
                "publisher_host": publisher_host,
                "publisher_id": publisher_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        installation_id = d.pop("installation_id")

        operation_id = d.pop("operation_id")

        provider_host = d.pop("provider_host")

        publisher_host = d.pop("publisher_host")

        publisher_id = d.pop("publisher_id")

        external_release_operation = cls(
            installation_id=installation_id,
            operation_id=operation_id,
            provider_host=provider_host,
            publisher_host=publisher_host,
            publisher_id=publisher_id,
        )

        external_release_operation.additional_properties = d
        return external_release_operation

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
