from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PersonalServiceNoticesUpdate")


@_attrs_define
class PersonalServiceNoticesUpdate:
    """
    Attributes:
        service_notices (bool):
        wording_version (int): The version returned with the service wording the person saw.
    """

    service_notices: bool
    wording_version: int

    def to_dict(self) -> dict[str, Any]:
        service_notices = self.service_notices

        wording_version = self.wording_version

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "service_notices": service_notices,
                "wording_version": wording_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        service_notices = d.pop("service_notices")

        wording_version = d.pop("wording_version")

        personal_service_notices_update = cls(
            service_notices=service_notices,
            wording_version=wording_version,
        )

        return personal_service_notices_update
