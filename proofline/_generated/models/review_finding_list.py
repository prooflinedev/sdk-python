from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.found_review_status import FoundReviewStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_finding_assessment import ReviewFindingAssessment
    from ..models.review_finding_code_assessment import ReviewFindingCodeAssessment
    from ..models.review_finding_summary import ReviewFindingSummary
    from ..models.review_investigation_summary import ReviewInvestigationSummary


T = TypeVar("T", bound="ReviewFindingList")


@_attrs_define
class ReviewFindingList:
    """
    Attributes:
        assessments (list[ReviewFindingAssessment]): Each assessment's status, gaps and check results, so neither an
             incomplete review nor a blocked check reads as a review without
             findings.
        items (list[ReviewFindingSummary | ReviewInvestigationSummary]):
        review_status (FoundReviewStatus):
        total (int):
        truncated (bool):
        code_assessment (None | ReviewFindingCodeAssessment | Unset):
    """

    assessments: list[ReviewFindingAssessment]
    items: list[ReviewFindingSummary | ReviewInvestigationSummary]
    review_status: FoundReviewStatus
    total: int
    truncated: bool
    code_assessment: None | ReviewFindingCodeAssessment | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_finding_code_assessment import ReviewFindingCodeAssessment  # noqa: PLC0415
        from ..models.review_finding_summary import ReviewFindingSummary  # noqa: PLC0415

        assessments = []
        for assessments_item_data in self.assessments:
            assessments_item = assessments_item_data.to_dict()
            assessments.append(assessments_item)

        items = []
        for items_item_data in self.items:
            items_item: dict[str, Any]
            if isinstance(items_item_data, ReviewFindingSummary):
                items_item = items_item_data.to_dict()
            else:
                items_item = items_item_data.to_dict()

            items.append(items_item)

        review_status = self.review_status.value

        total = self.total

        truncated = self.truncated

        code_assessment: dict[str, Any] | None | Unset
        if isinstance(self.code_assessment, Unset):
            code_assessment = UNSET
        elif isinstance(self.code_assessment, ReviewFindingCodeAssessment):
            code_assessment = self.code_assessment.to_dict()
        else:
            code_assessment = self.code_assessment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assessments": assessments,
                "items": items,
                "review_status": review_status,
                "total": total,
                "truncated": truncated,
            }
        )
        if code_assessment is not UNSET:
            field_dict["code_assessment"] = code_assessment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_finding_assessment import ReviewFindingAssessment  # noqa: PLC0415
        from ..models.review_finding_code_assessment import ReviewFindingCodeAssessment  # noqa: PLC0415
        from ..models.review_finding_summary import ReviewFindingSummary  # noqa: PLC0415
        from ..models.review_investigation_summary import ReviewInvestigationSummary  # noqa: PLC0415

        d = dict(src_dict)
        assessments = []
        _assessments = d.pop("assessments")
        for assessments_item_data in _assessments:
            assessments_item = ReviewFindingAssessment.from_dict(assessments_item_data)

            assessments.append(assessments_item)

        items = []
        _items = d.pop("items")
        for items_item_data in _items:

            def _parse_items_item(
                data: object,
            ) -> ReviewFindingSummary | ReviewInvestigationSummary:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    componentsschemas_review_finding_item_type_0 = ReviewFindingSummary.from_dict(
                        data
                    )

                    return componentsschemas_review_finding_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_review_finding_item_type_1 = ReviewInvestigationSummary.from_dict(
                    data
                )

                return componentsschemas_review_finding_item_type_1

            items_item = _parse_items_item(items_item_data)

            items.append(items_item)

        review_status = FoundReviewStatus(d.pop("review_status"))

        total = d.pop("total")

        truncated = d.pop("truncated")

        def _parse_code_assessment(data: object) -> None | ReviewFindingCodeAssessment | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                code_assessment_type_0 = ReviewFindingCodeAssessment.from_dict(data)

                return code_assessment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewFindingCodeAssessment | Unset, data)

        code_assessment = _parse_code_assessment(d.pop("code_assessment", UNSET))

        review_finding_list = cls(
            assessments=assessments,
            items=items,
            review_status=review_status,
            total=total,
            truncated=truncated,
            code_assessment=code_assessment,
        )

        review_finding_list.additional_properties = d
        return review_finding_list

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
