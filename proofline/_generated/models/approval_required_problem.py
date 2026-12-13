from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ApprovalRequiredProblem")


@_attrs_define
class ApprovalRequiredProblem:
    """A configuration change is waiting for an administrator's decision.

    Attributes:
        approval_categories (list[str]): The registry categories recorded when the proposal was submitted.
        approval_id (UUID): The stored proposal to use for approval status reads.
        approval_url (str): The absolute browser link for an administrator to review this proposal.
        detail (str): How the caller can continue.
        status (Literal[409]): The HTTP status of the response.
        title (str): A short description of the conflict.
        type_ (Literal['urn:proofline:api:v2:approval_required']): Identifies a pending approval to clients handling an
            API v2 conflict.
    """

    approval_categories: list[str]
    approval_id: UUID
    approval_url: str
    detail: str
    status: Literal[409]
    title: str
    type_: Literal["urn:proofline:api:v2:approval_required"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        approval_categories = self.approval_categories

        approval_id = str(self.approval_id)

        approval_url = self.approval_url

        detail = self.detail

        status = self.status

        title = self.title

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "approval_categories": approval_categories,
                "approval_id": approval_id,
                "approval_url": approval_url,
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
        approval_categories = cast(list[str], d.pop("approval_categories"))

        approval_id = UUID(d.pop("approval_id"))

        approval_url = d.pop("approval_url")

        detail = d.pop("detail")

        status = cast(Literal[409], d.pop("status"))
        if status != 409:
            raise ValueError(f"status must match const 409, got '{status}'")

        title = d.pop("title")

        type_ = cast(Literal["urn:proofline:api:v2:approval_required"], d.pop("type"))
        if type_ != "urn:proofline:api:v2:approval_required":
            raise ValueError(
                f"type must match const 'urn:proofline:api:v2:approval_required', got '{type_}'"
            )

        approval_required_problem = cls(
            approval_categories=approval_categories,
            approval_id=approval_id,
            approval_url=approval_url,
            detail=detail,
            status=status,
            title=title,
            type_=type_,
        )

        approval_required_problem.additional_properties = d
        return approval_required_problem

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
