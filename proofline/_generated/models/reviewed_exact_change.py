from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reviewed_subject import ReviewedSubject


T = TypeVar("T", bound="ReviewedExactChange")


@_attrs_define
class ReviewedExactChange:
    """
    Attributes:
        subjects (list[ReviewedSubject]):
        base_commit_sha (None | str | Unset):
        head_commit_sha (None | str | Unset):
        repository_id (None | Unset | UUID):
    """

    subjects: list[ReviewedSubject]
    base_commit_sha: None | str | Unset = UNSET
    head_commit_sha: None | str | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        subjects = []
        for subjects_item_data in self.subjects:
            subjects_item = subjects_item_data.to_dict()
            subjects.append(subjects_item)

        base_commit_sha: None | str | Unset
        if isinstance(self.base_commit_sha, Unset):
            base_commit_sha = UNSET
        else:
            base_commit_sha = self.base_commit_sha

        head_commit_sha: None | str | Unset
        if isinstance(self.head_commit_sha, Unset):
            head_commit_sha = UNSET
        else:
            head_commit_sha = self.head_commit_sha

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "subjects": subjects,
            }
        )
        if base_commit_sha is not UNSET:
            field_dict["base_commit_sha"] = base_commit_sha
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reviewed_subject import ReviewedSubject  # noqa: PLC0415

        d = dict(src_dict)
        subjects = []
        _subjects = d.pop("subjects")
        for subjects_item_data in _subjects:
            subjects_item = ReviewedSubject.from_dict(subjects_item_data)

            subjects.append(subjects_item)

        def _parse_base_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_commit_sha = _parse_base_commit_sha(d.pop("base_commit_sha", UNSET))

        def _parse_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_sha = _parse_head_commit_sha(d.pop("head_commit_sha", UNSET))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        reviewed_exact_change = cls(
            subjects=subjects,
            base_commit_sha=base_commit_sha,
            head_commit_sha=head_commit_sha,
            repository_id=repository_id,
        )

        reviewed_exact_change.additional_properties = d
        return reviewed_exact_change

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
