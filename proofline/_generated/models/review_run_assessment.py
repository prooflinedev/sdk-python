from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.found_review_status import FoundReviewStatus
from ..models.review_run_reason_code import ReviewRunReasonCode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_run_checks import ReviewRunChecks


T = TypeVar("T", bound="ReviewRunAssessment")


@_attrs_define
class ReviewRunAssessment:
    """
    Attributes:
        checks (ReviewRunChecks): An assessment's deterministic checks as the customer review API serves
             them: the receipt status and each check's closed result. World's
             explanation and evaluation details stay out.
        environment (str): The environment's display name, secret-masked.
        environment_id (UUID): The environment the assessment recorded.
        id (UUID):
        status (FoundReviewStatus):
        incompleteness_kind (Literal['EVIDENCE_UNAVAILABLE'] | Literal['HYPOTHESES_UNRESOLVED'] |
            Literal['MODEL_BUDGET_EXHAUSTED'] | Literal['NOT_CONFIGURED'] | Literal['POLICY_EXCLUDED'] | None | Unset):
        reason_codes (list[ReviewRunReasonCode] | None | Unset):
    """

    checks: ReviewRunChecks
    environment: str
    environment_id: UUID
    id: UUID
    status: FoundReviewStatus
    incompleteness_kind: (
        Literal["EVIDENCE_UNAVAILABLE"]
        | Literal["HYPOTHESES_UNRESOLVED"]
        | Literal["MODEL_BUDGET_EXHAUSTED"]
        | Literal["NOT_CONFIGURED"]
        | Literal["POLICY_EXCLUDED"]
        | None
        | Unset
    ) = UNSET
    reason_codes: list[ReviewRunReasonCode] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks = self.checks.to_dict()

        environment = self.environment

        environment_id = str(self.environment_id)

        id = str(self.id)

        status = self.status.value

        incompleteness_kind: (
            Literal["EVIDENCE_UNAVAILABLE"]
            | Literal["HYPOTHESES_UNRESOLVED"]
            | Literal["MODEL_BUDGET_EXHAUSTED"]
            | Literal["NOT_CONFIGURED"]
            | Literal["POLICY_EXCLUDED"]
            | None
            | Unset
        )
        if isinstance(self.incompleteness_kind, Unset):
            incompleteness_kind = UNSET
        else:
            incompleteness_kind = self.incompleteness_kind

        reason_codes: list[str] | None | Unset
        if isinstance(self.reason_codes, Unset):
            reason_codes = UNSET
        elif isinstance(self.reason_codes, list):
            reason_codes = []
            for reason_codes_type_0_item_data in self.reason_codes:
                reason_codes_type_0_item = reason_codes_type_0_item_data.value
                reason_codes.append(reason_codes_type_0_item)

        else:
            reason_codes = self.reason_codes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "checks": checks,
                "environment": environment,
                "environment_id": environment_id,
                "id": id,
                "status": status,
            }
        )
        if incompleteness_kind is not UNSET:
            field_dict["incompleteness_kind"] = incompleteness_kind
        if reason_codes is not UNSET:
            field_dict["reason_codes"] = reason_codes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_run_checks import ReviewRunChecks  # noqa: PLC0415

        d = dict(src_dict)
        checks = ReviewRunChecks.from_dict(d.pop("checks"))

        environment = d.pop("environment")

        environment_id = UUID(d.pop("environment_id"))

        id = UUID(d.pop("id"))

        status = FoundReviewStatus(d.pop("status"))

        def _parse_incompleteness_kind(
            data: object,
        ) -> (
            Literal["EVIDENCE_UNAVAILABLE"]
            | Literal["HYPOTHESES_UNRESOLVED"]
            | Literal["MODEL_BUDGET_EXHAUSTED"]
            | Literal["NOT_CONFIGURED"]
            | Literal["POLICY_EXCLUDED"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "NOT_CONFIGURED"):
                    raise TypeError()
                componentsschemas_incompleteness_type_0 = cast(Literal["NOT_CONFIGURED"], data)
                if componentsschemas_incompleteness_type_0 != "NOT_CONFIGURED":
                    raise ValueError(
                        f"/components/schemas/Incompleteness_type_0 must match const 'NOT_CONFIGURED', got '{componentsschemas_incompleteness_type_0}'"
                    )
                return componentsschemas_incompleteness_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "POLICY_EXCLUDED"):
                    raise TypeError()
                componentsschemas_incompleteness_type_1 = cast(Literal["POLICY_EXCLUDED"], data)
                if componentsschemas_incompleteness_type_1 != "POLICY_EXCLUDED":
                    raise ValueError(
                        f"/components/schemas/Incompleteness_type_1 must match const 'POLICY_EXCLUDED', got '{componentsschemas_incompleteness_type_1}'"
                    )
                return componentsschemas_incompleteness_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "EVIDENCE_UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_incompleteness_type_2 = cast(
                    Literal["EVIDENCE_UNAVAILABLE"], data
                )
                if componentsschemas_incompleteness_type_2 != "EVIDENCE_UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/Incompleteness_type_2 must match const 'EVIDENCE_UNAVAILABLE', got '{componentsschemas_incompleteness_type_2}'"
                    )
                return componentsschemas_incompleteness_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "HYPOTHESES_UNRESOLVED"):
                    raise TypeError()
                componentsschemas_incompleteness_type_3 = cast(
                    Literal["HYPOTHESES_UNRESOLVED"], data
                )
                if componentsschemas_incompleteness_type_3 != "HYPOTHESES_UNRESOLVED":
                    raise ValueError(
                        f"/components/schemas/Incompleteness_type_3 must match const 'HYPOTHESES_UNRESOLVED', got '{componentsschemas_incompleteness_type_3}'"
                    )
                return componentsschemas_incompleteness_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MODEL_BUDGET_EXHAUSTED"):
                    raise TypeError()
                componentsschemas_incompleteness_type_4 = cast(
                    Literal["MODEL_BUDGET_EXHAUSTED"], data
                )
                if componentsschemas_incompleteness_type_4 != "MODEL_BUDGET_EXHAUSTED":
                    raise ValueError(
                        f"/components/schemas/Incompleteness_type_4 must match const 'MODEL_BUDGET_EXHAUSTED', got '{componentsschemas_incompleteness_type_4}'"
                    )
                return componentsschemas_incompleteness_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["EVIDENCE_UNAVAILABLE"]
                | Literal["HYPOTHESES_UNRESOLVED"]
                | Literal["MODEL_BUDGET_EXHAUSTED"]
                | Literal["NOT_CONFIGURED"]
                | Literal["POLICY_EXCLUDED"]
                | None
                | Unset,
                data,
            )

        incompleteness_kind = _parse_incompleteness_kind(d.pop("incompleteness_kind", UNSET))

        def _parse_reason_codes(data: object) -> list[ReviewRunReasonCode] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reason_codes_type_0 = []
                _reason_codes_type_0 = data
                for reason_codes_type_0_item_data in _reason_codes_type_0:
                    reason_codes_type_0_item = ReviewRunReasonCode(reason_codes_type_0_item_data)

                    reason_codes_type_0.append(reason_codes_type_0_item)

                return reason_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReviewRunReasonCode] | None | Unset, data)

        reason_codes = _parse_reason_codes(d.pop("reason_codes", UNSET))

        review_run_assessment = cls(
            checks=checks,
            environment=environment,
            environment_id=environment_id,
            id=id,
            status=status,
            incompleteness_kind=incompleteness_kind,
            reason_codes=reason_codes,
        )

        review_run_assessment.additional_properties = d
        return review_run_assessment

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
