from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_finding_detail import ReviewFindingDetail


T = TypeVar("T", bound="OpenFinding")


@_attrs_define
class OpenFinding:
    """One open finding series, by its newest occurrence.

    Attributes:
        assessment_id (UUID):
        current_review (bool): Whether the occurrence is in the review of the live head.
        finding (ReviewFindingDetail):
        finding_id (UUID):
        lane (str): `ENVIRONMENT` or `CODE`.
        review_id (UUID): The review that holds this occurrence.
        severity (str):
        environment_id (None | Unset | UUID): Null for a `CODE` finding.
        finding_series_id (None | Unset | UUID):
        head_commit_sha (None | str | Unset):
    """

    assessment_id: UUID
    current_review: bool
    finding: ReviewFindingDetail
    finding_id: UUID
    lane: str
    review_id: UUID
    severity: str
    environment_id: None | Unset | UUID = UNSET
    finding_series_id: None | Unset | UUID = UNSET
    head_commit_sha: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assessment_id = str(self.assessment_id)

        current_review = self.current_review

        finding = self.finding.to_dict()

        finding_id = str(self.finding_id)

        lane = self.lane

        review_id = str(self.review_id)

        severity = self.severity

        environment_id: None | str | Unset
        if isinstance(self.environment_id, Unset):
            environment_id = UNSET
        elif isinstance(self.environment_id, UUID):
            environment_id = str(self.environment_id)
        else:
            environment_id = self.environment_id

        finding_series_id: None | str | Unset
        if isinstance(self.finding_series_id, Unset):
            finding_series_id = UNSET
        elif isinstance(self.finding_series_id, UUID):
            finding_series_id = str(self.finding_series_id)
        else:
            finding_series_id = self.finding_series_id

        head_commit_sha: None | str | Unset
        if isinstance(self.head_commit_sha, Unset):
            head_commit_sha = UNSET
        else:
            head_commit_sha = self.head_commit_sha

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assessment_id": assessment_id,
                "current_review": current_review,
                "finding": finding,
                "finding_id": finding_id,
                "lane": lane,
                "review_id": review_id,
                "severity": severity,
            }
        )
        if environment_id is not UNSET:
            field_dict["environment_id"] = environment_id
        if finding_series_id is not UNSET:
            field_dict["finding_series_id"] = finding_series_id
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_finding_detail import ReviewFindingDetail  # noqa: PLC0415

        d = dict(src_dict)
        assessment_id = UUID(d.pop("assessment_id"))

        current_review = d.pop("current_review")

        finding = ReviewFindingDetail.from_dict(d.pop("finding"))

        finding_id = UUID(d.pop("finding_id"))

        lane = d.pop("lane")

        review_id = UUID(d.pop("review_id"))

        severity = d.pop("severity")

        def _parse_environment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                environment_id_type_0 = UUID(data)

                return environment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        environment_id = _parse_environment_id(d.pop("environment_id", UNSET))

        def _parse_finding_series_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finding_series_id_type_0 = UUID(data)

                return finding_series_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        finding_series_id = _parse_finding_series_id(d.pop("finding_series_id", UNSET))

        def _parse_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_sha = _parse_head_commit_sha(d.pop("head_commit_sha", UNSET))

        open_finding = cls(
            assessment_id=assessment_id,
            current_review=current_review,
            finding=finding,
            finding_id=finding_id,
            lane=lane,
            review_id=review_id,
            severity=severity,
            environment_id=environment_id,
            finding_series_id=finding_series_id,
            head_commit_sha=head_commit_sha,
        )

        open_finding.additional_properties = d
        return open_finding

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
