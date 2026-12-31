from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.model_warning import ModelWarning


T = TypeVar("T", bound="ClosedFirstReviewCandidate")


@_attrs_define
class ClosedFirstReviewCandidate:
    """
    Attributes:
        additions (int):
        changed_files (int):
        closed_at (datetime.datetime):
        deletions (int):
        merged (bool):
        pull_request_number (int):
        repository_full_name (str):
        repository_id (UUID):
        title (str): Provider text: render as text, never as markup.
        pull_request_url (None | str | Unset):
        model_warning (ModelWarning | None | Unset): Why a review of this pull request started now would check fixed
             rules only, from its repository's binding. The start response stays
             authoritative when the binding changes before the start.
    """

    additions: int
    changed_files: int
    closed_at: datetime.datetime
    deletions: int
    merged: bool
    pull_request_number: int
    repository_full_name: str
    repository_id: UUID
    title: str
    pull_request_url: None | str | Unset = UNSET
    model_warning: ModelWarning | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.model_warning import ModelWarning  # noqa: PLC0415

        additions = self.additions

        changed_files = self.changed_files

        closed_at = self.closed_at.isoformat()

        deletions = self.deletions

        merged = self.merged

        pull_request_number = self.pull_request_number

        repository_full_name = self.repository_full_name

        repository_id = str(self.repository_id)

        title = self.title

        pull_request_url: None | str | Unset
        if isinstance(self.pull_request_url, Unset):
            pull_request_url = UNSET
        else:
            pull_request_url = self.pull_request_url

        model_warning: dict[str, Any] | None | Unset
        if isinstance(self.model_warning, Unset):
            model_warning = UNSET
        elif isinstance(self.model_warning, ModelWarning):
            model_warning = self.model_warning.to_dict()
        else:
            model_warning = self.model_warning

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "additions": additions,
                "changed_files": changed_files,
                "closed_at": closed_at,
                "deletions": deletions,
                "merged": merged,
                "pull_request_number": pull_request_number,
                "repository_full_name": repository_full_name,
                "repository_id": repository_id,
                "title": title,
            }
        )
        if pull_request_url is not UNSET:
            field_dict["pull_request_url"] = pull_request_url
        if model_warning is not UNSET:
            field_dict["model_warning"] = model_warning

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.model_warning import ModelWarning  # noqa: PLC0415

        d = dict(src_dict)
        additions = d.pop("additions")

        changed_files = d.pop("changed_files")

        closed_at = datetime.datetime.fromisoformat(d.pop("closed_at"))

        deletions = d.pop("deletions")

        merged = d.pop("merged")

        pull_request_number = d.pop("pull_request_number")

        repository_full_name = d.pop("repository_full_name")

        repository_id = UUID(d.pop("repository_id"))

        title = d.pop("title")

        def _parse_pull_request_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_url = _parse_pull_request_url(d.pop("pull_request_url", UNSET))

        def _parse_model_warning(data: object) -> ModelWarning | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_warning_type_0 = ModelWarning.from_dict(data)

                return model_warning_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ModelWarning | None | Unset, data)

        model_warning = _parse_model_warning(d.pop("model_warning", UNSET))

        closed_first_review_candidate = cls(
            additions=additions,
            changed_files=changed_files,
            closed_at=closed_at,
            deletions=deletions,
            merged=merged,
            pull_request_number=pull_request_number,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            title=title,
            pull_request_url=pull_request_url,
            model_warning=model_warning,
        )

        closed_first_review_candidate.additional_properties = d
        return closed_first_review_candidate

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
