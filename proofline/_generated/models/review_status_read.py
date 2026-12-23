from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.found_review_audit_mode import FoundReviewAuditMode
from ..models.found_review_kind import FoundReviewKind
from ..models.found_review_status import FoundReviewStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_run_assessment import ReviewRunAssessment
    from ..models.review_run_code_assessment import ReviewRunCodeAssessment
    from ..models.review_shipped_deploy import ReviewShippedDeploy
    from ..models.reviewed_exact_change import ReviewedExactChange


T = TypeVar("T", bound="ReviewStatusRead")


@_attrs_define
class ReviewStatusRead:
    """What `get_review_status` and its API v2 route answer: the review's
    status, and the deploys that shipped its pull request.

       Attributes:
           assessments (list[ReviewRunAssessment]):
           created_at (datetime.datetime):
           deploys (list[ReviewShippedDeploy]): Deploy history of a pull request review, never what an environment
                serves now. Absent when no deploy shipped it, for another kind of
                review and for a caller restricted to repositories.
           exact_change (ReviewedExactChange):
           id (UUID):
           kind (FoundReviewKind):
           status (FoundReviewStatus):
           audit_mode (FoundReviewAuditMode | None | Unset): Present only when the review is a whole-repository review.
           code_assessment (None | ReviewRunCodeAssessment | Unset):
           completed_at (datetime.datetime | None | Unset):
    """

    assessments: list[ReviewRunAssessment]
    created_at: datetime.datetime
    deploys: list[ReviewShippedDeploy]
    exact_change: ReviewedExactChange
    id: UUID
    kind: FoundReviewKind
    status: FoundReviewStatus
    audit_mode: FoundReviewAuditMode | None | Unset = UNSET
    code_assessment: None | ReviewRunCodeAssessment | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_run_code_assessment import ReviewRunCodeAssessment  # noqa: PLC0415

        assessments = []
        for assessments_item_data in self.assessments:
            assessments_item = assessments_item_data.to_dict()
            assessments.append(assessments_item)

        created_at = self.created_at.isoformat()

        deploys = []
        for deploys_item_data in self.deploys:
            deploys_item = deploys_item_data.to_dict()
            deploys.append(deploys_item)

        exact_change = self.exact_change.to_dict()

        id = str(self.id)

        kind = self.kind.value

        status = self.status.value

        audit_mode: None | str | Unset
        if isinstance(self.audit_mode, Unset):
            audit_mode = UNSET
        elif isinstance(self.audit_mode, FoundReviewAuditMode):
            audit_mode = self.audit_mode.value
        else:
            audit_mode = self.audit_mode

        code_assessment: dict[str, Any] | None | Unset
        if isinstance(self.code_assessment, Unset):
            code_assessment = UNSET
        elif isinstance(self.code_assessment, ReviewRunCodeAssessment):
            code_assessment = self.code_assessment.to_dict()
        else:
            code_assessment = self.code_assessment

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assessments": assessments,
                "created_at": created_at,
                "deploys": deploys,
                "exact_change": exact_change,
                "id": id,
                "kind": kind,
                "status": status,
            }
        )
        if audit_mode is not UNSET:
            field_dict["audit_mode"] = audit_mode
        if code_assessment is not UNSET:
            field_dict["code_assessment"] = code_assessment
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_run_assessment import ReviewRunAssessment  # noqa: PLC0415
        from ..models.review_run_code_assessment import ReviewRunCodeAssessment  # noqa: PLC0415
        from ..models.review_shipped_deploy import ReviewShippedDeploy  # noqa: PLC0415
        from ..models.reviewed_exact_change import ReviewedExactChange  # noqa: PLC0415

        d = dict(src_dict)
        assessments = []
        _assessments = d.pop("assessments")
        for assessments_item_data in _assessments:
            assessments_item = ReviewRunAssessment.from_dict(assessments_item_data)

            assessments.append(assessments_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        deploys = []
        _deploys = d.pop("deploys")
        for deploys_item_data in _deploys:
            deploys_item = ReviewShippedDeploy.from_dict(deploys_item_data)

            deploys.append(deploys_item)

        exact_change = ReviewedExactChange.from_dict(d.pop("exact_change"))

        id = UUID(d.pop("id"))

        kind = FoundReviewKind(d.pop("kind"))

        status = FoundReviewStatus(d.pop("status"))

        def _parse_audit_mode(data: object) -> FoundReviewAuditMode | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                audit_mode_type_0 = FoundReviewAuditMode(data)

                return audit_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FoundReviewAuditMode | None | Unset, data)

        audit_mode = _parse_audit_mode(d.pop("audit_mode", UNSET))

        def _parse_code_assessment(data: object) -> None | ReviewRunCodeAssessment | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                code_assessment_type_0 = ReviewRunCodeAssessment.from_dict(data)

                return code_assessment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewRunCodeAssessment | Unset, data)

        code_assessment = _parse_code_assessment(d.pop("code_assessment", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        review_status_read = cls(
            assessments=assessments,
            created_at=created_at,
            deploys=deploys,
            exact_change=exact_change,
            id=id,
            kind=kind,
            status=status,
            audit_mode=audit_mode,
            code_assessment=code_assessment,
            completed_at=completed_at,
        )

        review_status_read.additional_properties = d
        return review_status_read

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
