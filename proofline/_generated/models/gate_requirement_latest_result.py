from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gate_requirement_result import GateRequirementResult
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gate_requirement_deciding_service import GateRequirementDecidingService


T = TypeVar("T", bound="GateRequirementLatestResult")


@_attrs_define
class GateRequirementLatestResult:
    """A confirmed entry's result on the newest pull-request environment
    assessment, or delivered re-check of one, that asked it. A `SHADOW`
    assessment's result is never included.

       Attributes:
           explanation (str): Kian's explanation; for `NOT_ESTABLISHED`, why it could not establish
                the entry.
           rechecked (bool): Whether a re-check recorded the result, after a record the
                assessment cited changed.
           recorded_at (datetime.datetime):
           result (GateRequirementResult): What an assessment found for a confirmed entry.
           review_id (UUID): The review whose assessment recorded the result, or whose assessment
                the re-check asked again.
           set_by_change (bool): A `VIOLATED` required key the pull request itself sets for each
                service that violates it, which its review does not report.
           decided_by (list[GateRequirementDecidingService] | None | Unset): Each service whose judgement decided the
               result, in the order Kian
                judged them: for `VIOLATED`, every service that violates it. Null
                where the record keeps no judgements.
           pull_request_number (int | None | Unset):
    """

    explanation: str
    rechecked: bool
    recorded_at: datetime.datetime
    result: GateRequirementResult
    review_id: UUID
    set_by_change: bool
    decided_by: list[GateRequirementDecidingService] | None | Unset = UNSET
    pull_request_number: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        explanation = self.explanation

        rechecked = self.rechecked

        recorded_at = self.recorded_at.isoformat()

        result = self.result.value

        review_id = str(self.review_id)

        set_by_change = self.set_by_change

        decided_by: list[dict[str, Any]] | None | Unset
        if isinstance(self.decided_by, Unset):
            decided_by = UNSET
        elif isinstance(self.decided_by, list):
            decided_by = []
            for decided_by_type_0_item_data in self.decided_by:
                decided_by_type_0_item = decided_by_type_0_item_data.to_dict()
                decided_by.append(decided_by_type_0_item)

        else:
            decided_by = self.decided_by

        pull_request_number: int | None | Unset
        if isinstance(self.pull_request_number, Unset):
            pull_request_number = UNSET
        else:
            pull_request_number = self.pull_request_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "explanation": explanation,
                "rechecked": rechecked,
                "recorded_at": recorded_at,
                "result": result,
                "review_id": review_id,
                "set_by_change": set_by_change,
            }
        )
        if decided_by is not UNSET:
            field_dict["decided_by"] = decided_by
        if pull_request_number is not UNSET:
            field_dict["pull_request_number"] = pull_request_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_deciding_service import GateRequirementDecidingService  # noqa: PLC0415

        d = dict(src_dict)
        explanation = d.pop("explanation")

        rechecked = d.pop("rechecked")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recorded_at"))

        result = GateRequirementResult(d.pop("result"))

        review_id = UUID(d.pop("review_id"))

        set_by_change = d.pop("set_by_change")

        def _parse_decided_by(data: object) -> list[GateRequirementDecidingService] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                decided_by_type_0 = []
                _decided_by_type_0 = data
                for decided_by_type_0_item_data in _decided_by_type_0:
                    decided_by_type_0_item = GateRequirementDecidingService.from_dict(
                        decided_by_type_0_item_data
                    )

                    decided_by_type_0.append(decided_by_type_0_item)

                return decided_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GateRequirementDecidingService] | None | Unset, data)

        decided_by = _parse_decided_by(d.pop("decided_by", UNSET))

        def _parse_pull_request_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pull_request_number = _parse_pull_request_number(d.pop("pull_request_number", UNSET))

        gate_requirement_latest_result = cls(
            explanation=explanation,
            rechecked=rechecked,
            recorded_at=recorded_at,
            result=result,
            review_id=review_id,
            set_by_change=set_by_change,
            decided_by=decided_by,
            pull_request_number=pull_request_number,
        )

        gate_requirement_latest_result.additional_properties = d
        return gate_requirement_latest_result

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
