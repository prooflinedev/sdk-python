from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_finding_placement import ReviewFindingPlacement
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ReviewFindingSummary")


@_attrs_define
class ReviewFindingSummary:
    """
    Attributes:
        assessment_id (UUID):
        id (UUID):
        lifecycle_state (str):
        severity (str):
        base_commit_sha (None | str | Unset):
        claim (None | Unset | Untrusted):
        environment (None | str | Unset):
        external_validation (None | str | Unset):
        head_commit_sha (None | str | Unset):
        lane (None | str | Unset):
        placement (None | ReviewFindingPlacement | Unset):
        risk_domain (None | Unset | Untrusted):
    """

    assessment_id: UUID
    id: UUID
    lifecycle_state: str
    severity: str
    base_commit_sha: None | str | Unset = UNSET
    claim: None | Unset | Untrusted = UNSET
    environment: None | str | Unset = UNSET
    external_validation: None | str | Unset = UNSET
    head_commit_sha: None | str | Unset = UNSET
    lane: None | str | Unset = UNSET
    placement: None | ReviewFindingPlacement | Unset = UNSET
    risk_domain: None | Unset | Untrusted = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_finding_placement import ReviewFindingPlacement  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        assessment_id = str(self.assessment_id)

        id = str(self.id)

        lifecycle_state = self.lifecycle_state

        severity = self.severity

        base_commit_sha: None | str | Unset
        if isinstance(self.base_commit_sha, Unset):
            base_commit_sha = UNSET
        else:
            base_commit_sha = self.base_commit_sha

        claim: dict[str, Any] | None | Unset
        if isinstance(self.claim, Unset):
            claim = UNSET
        elif isinstance(self.claim, Untrusted):
            claim = self.claim.to_dict()
        else:
            claim = self.claim

        environment: None | str | Unset
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        external_validation: None | str | Unset
        if isinstance(self.external_validation, Unset):
            external_validation = UNSET
        else:
            external_validation = self.external_validation

        head_commit_sha: None | str | Unset
        if isinstance(self.head_commit_sha, Unset):
            head_commit_sha = UNSET
        else:
            head_commit_sha = self.head_commit_sha

        lane: None | str | Unset
        if isinstance(self.lane, Unset):
            lane = UNSET
        else:
            lane = self.lane

        placement: dict[str, Any] | None | Unset
        if isinstance(self.placement, Unset):
            placement = UNSET
        elif isinstance(self.placement, ReviewFindingPlacement):
            placement = self.placement.to_dict()
        else:
            placement = self.placement

        risk_domain: dict[str, Any] | None | Unset
        if isinstance(self.risk_domain, Unset):
            risk_domain = UNSET
        elif isinstance(self.risk_domain, Untrusted):
            risk_domain = self.risk_domain.to_dict()
        else:
            risk_domain = self.risk_domain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assessment_id": assessment_id,
                "id": id,
                "lifecycle_state": lifecycle_state,
                "severity": severity,
            }
        )
        if base_commit_sha is not UNSET:
            field_dict["base_commit_sha"] = base_commit_sha
        if claim is not UNSET:
            field_dict["claim"] = claim
        if environment is not UNSET:
            field_dict["environment"] = environment
        if external_validation is not UNSET:
            field_dict["external_validation"] = external_validation
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha
        if lane is not UNSET:
            field_dict["lane"] = lane
        if placement is not UNSET:
            field_dict["placement"] = placement
        if risk_domain is not UNSET:
            field_dict["risk_domain"] = risk_domain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_finding_placement import ReviewFindingPlacement  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        assessment_id = UUID(d.pop("assessment_id"))

        id = UUID(d.pop("id"))

        lifecycle_state = d.pop("lifecycle_state")

        severity = d.pop("severity")

        def _parse_base_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_commit_sha = _parse_base_commit_sha(d.pop("base_commit_sha", UNSET))

        def _parse_claim(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                claim_type_0 = Untrusted.from_dict(data)

                return claim_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        claim = _parse_claim(d.pop("claim", UNSET))

        def _parse_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment = _parse_environment(d.pop("environment", UNSET))

        def _parse_external_validation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_validation = _parse_external_validation(d.pop("external_validation", UNSET))

        def _parse_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_sha = _parse_head_commit_sha(d.pop("head_commit_sha", UNSET))

        def _parse_lane(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lane = _parse_lane(d.pop("lane", UNSET))

        def _parse_placement(data: object) -> None | ReviewFindingPlacement | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                placement_type_0 = ReviewFindingPlacement.from_dict(data)

                return placement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewFindingPlacement | Unset, data)

        placement = _parse_placement(d.pop("placement", UNSET))

        def _parse_risk_domain(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                risk_domain_type_0 = Untrusted.from_dict(data)

                return risk_domain_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        risk_domain = _parse_risk_domain(d.pop("risk_domain", UNSET))

        review_finding_summary = cls(
            assessment_id=assessment_id,
            id=id,
            lifecycle_state=lifecycle_state,
            severity=severity,
            base_commit_sha=base_commit_sha,
            claim=claim,
            environment=environment,
            external_validation=external_validation,
            head_commit_sha=head_commit_sha,
            lane=lane,
            placement=placement,
            risk_domain=risk_domain,
        )

        review_finding_summary.additional_properties = d
        return review_finding_summary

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
