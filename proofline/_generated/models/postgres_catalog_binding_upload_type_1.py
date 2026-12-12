from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PostgresCatalogBindingUploadType1")


@_attrs_define
class PostgresCatalogBindingUploadType1:
    """
    Attributes:
        observed_at (datetime.datetime):
        reason (str): The worker's refusal reason, limited to 200 characters at registration.
        state (Literal['refused']):
    """

    observed_at: datetime.datetime
    reason: str
    state: Literal["refused"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        observed_at = self.observed_at.isoformat()

        reason = self.reason

        state = self.state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "observed_at": observed_at,
                "reason": reason,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        observed_at = datetime.datetime.fromisoformat(d.pop("observed_at"))

        reason = d.pop("reason")

        state = cast(Literal["refused"], d.pop("state"))
        if state != "refused":
            raise ValueError(f"state must match const 'refused', got '{state}'")

        postgres_catalog_binding_upload_type_1 = cls(
            observed_at=observed_at,
            reason=reason,
            state=state,
        )

        postgres_catalog_binding_upload_type_1.additional_properties = d
        return postgres_catalog_binding_upload_type_1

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
