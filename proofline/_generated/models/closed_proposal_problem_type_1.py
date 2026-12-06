from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ClosedProposalProblemType1")


@_attrs_define
class ClosedProposalProblemType1:
    """
    Attributes:
        status (int):
        title (str):
        type_ (Literal['urn:proofline:api:v2:approval_rejected']):
    """

    status: int
    title: str
    type_: Literal["urn:proofline:api:v2:approval_rejected"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        title = self.title

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
                "title": title,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = d.pop("status")

        title = d.pop("title")

        type_ = cast(Literal["urn:proofline:api:v2:approval_rejected"], d.pop("type"))
        if type_ != "urn:proofline:api:v2:approval_rejected":
            raise ValueError(
                f"type must match const 'urn:proofline:api:v2:approval_rejected', got '{type_}'"
            )

        closed_proposal_problem_type_1 = cls(
            status=status,
            title=title,
            type_=type_,
        )

        closed_proposal_problem_type_1.additional_properties = d
        return closed_proposal_problem_type_1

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
