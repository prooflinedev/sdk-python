from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SsoDomainChallenge")


@_attrs_define
class SsoDomainChallenge:
    """The DNS TXT record that proves this organization controls an email domain.

    Attributes:
        domain (str):
        proven (bool): Whether the domain's DNS publishes the record now. Only a proven domain
             can be claimed by an enterprise connection.
        record_name (str): The TXT record's owner name.
        record_value (str): The TXT record's value.
    """

    domain: str
    proven: bool
    record_name: str
    record_value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        domain = self.domain

        proven = self.proven

        record_name = self.record_name

        record_value = self.record_value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "domain": domain,
                "proven": proven,
                "record_name": record_name,
                "record_value": record_value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        domain = d.pop("domain")

        proven = d.pop("proven")

        record_name = d.pop("record_name")

        record_value = d.pop("record_value")

        sso_domain_challenge = cls(
            domain=domain,
            proven=proven,
            record_name=record_name,
            record_value=record_value,
        )

        sso_domain_challenge.additional_properties = d
        return sso_domain_challenge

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
