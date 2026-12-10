from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.configuration_lock_owner import ConfigurationLockOwner


T = TypeVar("T", bound="KeyLockedProblemType0")


@_attrs_define
class KeyLockedProblemType0:
    """
    Attributes:
        detail (str):
        key (str):
        owner (ConfigurationLockOwner):
        status (int):
        title (str):
        type_ (Literal['urn:proofline:api:v2:key_locked']):
    """

    detail: str
    key: str
    owner: ConfigurationLockOwner
    status: int
    title: str
    type_: Literal["urn:proofline:api:v2:key_locked"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        key = self.key

        owner = self.owner.to_dict()

        status = self.status

        title = self.title

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "key": key,
                "owner": owner,
                "status": status,
                "title": title,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_lock_owner import ConfigurationLockOwner  # noqa: PLC0415

        d = dict(src_dict)
        detail = d.pop("detail")

        key = d.pop("key")

        owner = ConfigurationLockOwner.from_dict(d.pop("owner"))

        status = d.pop("status")

        title = d.pop("title")

        type_ = cast(Literal["urn:proofline:api:v2:key_locked"], d.pop("type"))
        if type_ != "urn:proofline:api:v2:key_locked":
            raise ValueError(
                f"type must match const 'urn:proofline:api:v2:key_locked', got '{type_}'"
            )

        key_locked_problem_type_0 = cls(
            detail=detail,
            key=key,
            owner=owner,
            status=status,
            title=title,
            type_=type_,
        )

        key_locked_problem_type_0.additional_properties = d
        return key_locked_problem_type_0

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
