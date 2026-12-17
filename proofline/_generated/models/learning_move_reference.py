from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.change_provider import ChangeProvider
from ..models.review_md_move_status import ReviewMdMoveStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="LearningMoveReference")


@_attrs_define
class LearningMoveReference:
    """
    Attributes:
        id (UUID):
        status (ReviewMdMoveStatus): The state of one request, exhaustively.
        pull_request_url (None | str | Unset): URL of the pull request or merge request once Proofline records it.
        source_provider (ChangeProvider | Unset): Which provider the change opens on, so the console can name it.
            Default: ChangeProvider.GITHUB.
    """

    id: UUID
    status: ReviewMdMoveStatus
    pull_request_url: None | str | Unset = UNSET
    source_provider: ChangeProvider | Unset = ChangeProvider.GITHUB
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        pull_request_url: None | str | Unset
        if isinstance(self.pull_request_url, Unset):
            pull_request_url = UNSET
        else:
            pull_request_url = self.pull_request_url

        source_provider: str | Unset = UNSET
        if not isinstance(self.source_provider, Unset):
            source_provider = self.source_provider.value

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
        if source_provider is not UNSET:
            field_dict["source_provider"] = source_provider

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

        _source_provider = d.pop("source_provider", UNSET)
        source_provider: ChangeProvider | Unset
        if isinstance(_source_provider, Unset):
            source_provider = UNSET
        else:
            source_provider = ChangeProvider(_source_provider)

        learning_move_reference = cls(
            id=id,
            status=status,
            pull_request_url=pull_request_url,
            source_provider=source_provider,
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
