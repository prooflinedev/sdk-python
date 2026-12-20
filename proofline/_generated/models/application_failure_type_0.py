from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ApplicationFailureType0")


@_attrs_define
class ApplicationFailureType0:
    """The link ended, or the organization stopped being active, after this
    request was admitted. The next request lists it no more.

       Attributes:
           reason (Literal['NO_LONGER_LINKED']):
    """

    reason: Literal["NO_LONGER_LINKED"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = cast(Literal["NO_LONGER_LINKED"], d.pop("reason"))
        if reason != "NO_LONGER_LINKED":
            raise ValueError(f"reason must match const 'NO_LONGER_LINKED', got '{reason}'")

        application_failure_type_0 = cls(
            reason=reason,
        )

        application_failure_type_0.additional_properties = d
        return application_failure_type_0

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
