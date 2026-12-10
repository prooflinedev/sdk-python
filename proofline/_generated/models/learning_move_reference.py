from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.review_md_move_status import ReviewMdMoveStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="LearningMoveReference")


@_attrs_define
class LearningMoveReference:
    """
    Attributes:
        id (UUID):
        status (ReviewMdMoveStatus): The state of one request, exhaustively.
        pull_request_url (None | str | Unset): The pull request URL once Proofline records it.
    """

    id: UUID
    status: ReviewMdMoveStatus
    pull_request_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        pull_request_url: None | str | Unset
        if isinstance(self.pull_request_url, Unset):
            pull_request_url = UNSET
        else:
            pull_request_url = self.pull_request_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )
        if pull_request_url is not UNSET:
            field_dict["pull_request_url"] = pull_request_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = ReviewMdMoveStatus(d.pop("status"))

        def _parse_pull_request_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_url = _parse_pull_request_url(d.pop("pull_request_url", UNSET))

        learning_move_reference = cls(
            id=id,
            status=status,
            pull_request_url=pull_request_url,
        )

        learning_move_reference.additional_properties = d
        return learning_move_reference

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
