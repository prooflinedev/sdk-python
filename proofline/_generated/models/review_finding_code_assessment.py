from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewFindingCodeAssessment")


@_attrs_define
class ReviewFindingCodeAssessment:
    """
    Attributes:
        base_commit_sha (str):
        finding_count (int):
        head_commit_sha (str):
        id (UUID):
        lane (str):
        status (str):
        incompleteness_kind (None | str | Unset):
    """

    base_commit_sha: str
    finding_count: int
    head_commit_sha: str
    id: UUID
    lane: str
    status: str
    incompleteness_kind: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        base_commit_sha = self.base_commit_sha

        finding_count = self.finding_count

        head_commit_sha = self.head_commit_sha

        id = str(self.id)

        lane = self.lane

        status = self.status

        incompleteness_kind: None | str | Unset
        if isinstance(self.incompleteness_kind, Unset):
            incompleteness_kind = UNSET
        else:
            incompleteness_kind = self.incompleteness_kind

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "base_commit_sha": base_commit_sha,
                "finding_count": finding_count,
                "head_commit_sha": head_commit_sha,
                "id": id,
                "lane": lane,
                "status": status,
            }
        )
        if incompleteness_kind is not UNSET:
            field_dict["incompleteness_kind"] = incompleteness_kind

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        base_commit_sha = d.pop("base_commit_sha")

        finding_count = d.pop("finding_count")

        head_commit_sha = d.pop("head_commit_sha")

        id = UUID(d.pop("id"))

        lane = d.pop("lane")

        status = d.pop("status")

        def _parse_incompleteness_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        incompleteness_kind = _parse_incompleteness_kind(d.pop("incompleteness_kind", UNSET))

        review_finding_code_assessment = cls(
            base_commit_sha=base_commit_sha,
            finding_count=finding_count,
            head_commit_sha=head_commit_sha,
            id=id,
            lane=lane,
            status=status,
            incompleteness_kind=incompleteness_kind,
        )

        review_finding_code_assessment.additional_properties = d
        return review_finding_code_assessment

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
