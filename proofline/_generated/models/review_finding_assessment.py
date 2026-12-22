from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_run_checks import ReviewRunChecks


T = TypeVar("T", bound="ReviewFindingAssessment")


@_attrs_define
class ReviewFindingAssessment:
    """
    Attributes:
        checks (ReviewRunChecks): An assessment's deterministic checks as the customer review API serves
             them: the receipt status and each check's closed result. World's
             explanation and evaluation details stay out.
        environment (str):
        environment_id (UUID):
        id (UUID):
        status (str):
        incompleteness_kind (None | str | Unset):
        reason_codes (list[str] | None | Unset):
    """

    checks: ReviewRunChecks
    environment: str
    environment_id: UUID
    id: UUID
    status: str
    incompleteness_kind: None | str | Unset = UNSET
    reason_codes: list[str] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        checks = self.checks.to_dict()

        environment = self.environment

        environment_id = str(self.environment_id)

        id = str(self.id)

        status = self.status

        incompleteness_kind: None | str | Unset
        if isinstance(self.incompleteness_kind, Unset):
            incompleteness_kind = UNSET
        else:
            incompleteness_kind = self.incompleteness_kind

        reason_codes: list[str] | None | Unset
        if isinstance(self.reason_codes, Unset):
            reason_codes = UNSET
        elif isinstance(self.reason_codes, list):
            reason_codes = self.reason_codes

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

        status = d.pop("status")

        def _parse_incompleteness_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        incompleteness_kind = _parse_incompleteness_kind(d.pop("incompleteness_kind", UNSET))

        def _parse_reason_codes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reason_codes_type_0 = cast(list[str], data)

                return reason_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        reason_codes = _parse_reason_codes(d.pop("reason_codes", UNSET))

        review_finding_assessment = cls(
            checks=checks,
            environment=environment,
            environment_id=environment_id,
            id=id,
            status=status,
            incompleteness_kind=incompleteness_kind,
            reason_codes=reason_codes,
        )

        review_finding_assessment.additional_properties = d
        return review_finding_assessment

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
