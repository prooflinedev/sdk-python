from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="InvalidFileValidationRequest")


@_attrs_define
class InvalidFileValidationRequest:
    """
    Attributes:
        detail (str):
        status (int):
        title (str):
        type_ (Literal['urn:proofline:api:v2:invalid_request']):
    """

    detail: str
    status: int
    title: str
    type_: Literal["urn:proofline:api:v2:invalid_request"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        detail = self.detail

        status = self.status

        title = self.title

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "detail": detail,
                "status": status,
                "title": title,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        detail = d.pop("detail")

        status = d.pop("status")

        title = d.pop("title")

        type_ = cast(Literal["urn:proofline:api:v2:invalid_request"], d.pop("type"))
        if type_ != "urn:proofline:api:v2:invalid_request":
            raise ValueError(
                f"type must match const 'urn:proofline:api:v2:invalid_request', got '{type_}'"
            )

        invalid_file_validation_request = cls(
            detail=detail,
            status=status,
            title=title,
            type_=type_,
        )

        invalid_file_validation_request.additional_properties = d
        return invalid_file_validation_request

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
