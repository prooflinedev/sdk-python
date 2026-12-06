from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RequestIdConflictProblem")


@_attrs_define
class RequestIdConflictProblem:
    """The request ID was already used for a different submission.
    The response says nothing about that earlier submission.

       Attributes:
           detail (str): How the caller can continue.
           status (Literal[409]): The HTTP status of the response.
           title (str): A short description of the conflict.
           type_ (Literal['urn:proofline:api:v2:request_id_conflict']): Identifies a reused request ID to clients handling
               an API v2 conflict.
    """

    detail: str
    status: Literal[409]
    title: str
    type_: Literal["urn:proofline:api:v2:request_id_conflict"]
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

        status = cast(Literal[409], d.pop("status"))
        if status != 409:
            raise ValueError(f"status must match const 409, got '{status}'")

        title = d.pop("title")

        type_ = cast(Literal["urn:proofline:api:v2:request_id_conflict"], d.pop("type"))
        if type_ != "urn:proofline:api:v2:request_id_conflict":
            raise ValueError(
                f"type must match const 'urn:proofline:api:v2:request_id_conflict', got '{type_}'"
            )

        request_id_conflict_problem = cls(
            detail=detail,
            status=status,
            title=title,
            type_=type_,
        )

        request_id_conflict_problem.additional_properties = d
        return request_id_conflict_problem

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
