from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PersonalServiceNotices")


@_attrs_define
class PersonalServiceNotices:
    """
    Attributes:
        service_notices (bool): Whether the person's latest choice is to receive service notices.
        service_notices_available (bool): Whether this person can choose service notices for organizations they
            administer.
        service_wording (str): What the delivery page shows beside the service notices choice.
        service_wording_version (int): The version of `service_wording`, which a change echoes back.
    """

    service_notices: bool
    service_notices_available: bool
    service_wording: str
    service_wording_version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        service_notices = self.service_notices

        service_notices_available = self.service_notices_available

        service_wording = self.service_wording

        service_wording_version = self.service_wording_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "service_notices": service_notices,
                "service_notices_available": service_notices_available,
                "service_wording": service_wording,
                "service_wording_version": service_wording_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_notices = d.pop("service_notices")

        service_notices_available = d.pop("service_notices_available")

        service_wording = d.pop("service_wording")

        service_wording_version = d.pop("service_wording_version")

        personal_service_notices = cls(
            service_notices=service_notices,
            service_notices_available=service_notices_available,
            service_wording=service_wording,
            service_wording_version=service_wording_version,
        )

        personal_service_notices.additional_properties = d
        return personal_service_notices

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
