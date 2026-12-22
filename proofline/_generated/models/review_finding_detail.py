from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.review_finding_placement import ReviewFindingPlacement
    from ..models.review_finding_reference import ReviewFindingReference
    from ..models.review_finding_support import ReviewFindingSupport
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ReviewFindingDetail")


@_attrs_define
class ReviewFindingDetail:
    """
    Attributes:
        assessment_id (UUID):
        evidence (list[ReviewFindingReference]):
        id (UUID):
        lifecycle_state (str):
        severity (str):
        base_commit_sha (None | str | Unset):
        claim (None | Unset | Untrusted):
        environment (None | str | Unset):
        external_validation (None | str | Unset):
        head_commit_sha (None | str | Unset):
        impact (None | Unset | Untrusted):
        lane (None | str | Unset):
        placement (None | ReviewFindingPlacement | Unset):
        remediation (None | Unset | Untrusted):
        risk_domain (None | Unset | Untrusted):
        supporting_evidence (None | ReviewFindingSupport | Unset):
    """

    assessment_id: UUID
    evidence: list[ReviewFindingReference]
    id: UUID
    lifecycle_state: str
    severity: str
    base_commit_sha: None | str | Unset = UNSET
    claim: None | Unset | Untrusted = UNSET
    environment: None | str | Unset = UNSET
    external_validation: None | str | Unset = UNSET
    head_commit_sha: None | str | Unset = UNSET
    impact: None | Unset | Untrusted = UNSET
    lane: None | str | Unset = UNSET
    placement: None | ReviewFindingPlacement | Unset = UNSET
    remediation: None | Unset | Untrusted = UNSET
    risk_domain: None | Unset | Untrusted = UNSET
    supporting_evidence: None | ReviewFindingSupport | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.review_finding_placement import ReviewFindingPlacement  # noqa: PLC0415
        from ..models.review_finding_support import ReviewFindingSupport  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        assessment_id = str(self.assessment_id)

        evidence = []
        for evidence_item_data in self.evidence:
            evidence_item = evidence_item_data.to_dict()
            evidence.append(evidence_item)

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

        impact: dict[str, Any] | None | Unset
        if isinstance(self.impact, Unset):
            impact = UNSET
        elif isinstance(self.impact, Untrusted):
            impact = self.impact.to_dict()
        else:
            impact = self.impact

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

        remediation: dict[str, Any] | None | Unset
        if isinstance(self.remediation, Unset):
            remediation = UNSET
        elif isinstance(self.remediation, Untrusted):
            remediation = self.remediation.to_dict()
        else:
            remediation = self.remediation

        risk_domain: dict[str, Any] | None | Unset
        if isinstance(self.risk_domain, Unset):
            risk_domain = UNSET
        elif isinstance(self.risk_domain, Untrusted):
            risk_domain = self.risk_domain.to_dict()
        else:
            risk_domain = self.risk_domain

        supporting_evidence: dict[str, Any] | None | Unset
        if isinstance(self.supporting_evidence, Unset):
            supporting_evidence = UNSET
        elif isinstance(self.supporting_evidence, ReviewFindingSupport):
            supporting_evidence = self.supporting_evidence.to_dict()
        else:
            supporting_evidence = self.supporting_evidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assessment_id": assessment_id,
                "evidence": evidence,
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
        if impact is not UNSET:
            field_dict["impact"] = impact
        if lane is not UNSET:
            field_dict["lane"] = lane
        if placement is not UNSET:
            field_dict["placement"] = placement
        if remediation is not UNSET:
            field_dict["remediation"] = remediation
        if risk_domain is not UNSET:
            field_dict["risk_domain"] = risk_domain
        if supporting_evidence is not UNSET:
            field_dict["supporting_evidence"] = supporting_evidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.review_finding_placement import ReviewFindingPlacement  # noqa: PLC0415
        from ..models.review_finding_reference import ReviewFindingReference  # noqa: PLC0415
        from ..models.review_finding_support import ReviewFindingSupport  # noqa: PLC0415
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        assessment_id = UUID(d.pop("assessment_id"))

        evidence = []
        _evidence = d.pop("evidence")
        for evidence_item_data in _evidence:
            evidence_item = ReviewFindingReference.from_dict(evidence_item_data)

            evidence.append(evidence_item)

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

        def _parse_impact(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                impact_type_0 = Untrusted.from_dict(data)

                return impact_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        impact = _parse_impact(d.pop("impact", UNSET))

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

        def _parse_remediation(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                remediation_type_0 = Untrusted.from_dict(data)

                return remediation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        remediation = _parse_remediation(d.pop("remediation", UNSET))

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

        def _parse_supporting_evidence(data: object) -> None | ReviewFindingSupport | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                supporting_evidence_type_0 = ReviewFindingSupport.from_dict(data)

                return supporting_evidence_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewFindingSupport | Unset, data)

        supporting_evidence = _parse_supporting_evidence(d.pop("supporting_evidence", UNSET))

        review_finding_detail = cls(
            assessment_id=assessment_id,
            evidence=evidence,
            id=id,
            lifecycle_state=lifecycle_state,
            severity=severity,
            base_commit_sha=base_commit_sha,
            claim=claim,
            environment=environment,
            external_validation=external_validation,
            head_commit_sha=head_commit_sha,
            impact=impact,
            lane=lane,
            placement=placement,
            remediation=remediation,
            risk_domain=risk_domain,
            supporting_evidence=supporting_evidence,
        )

        review_finding_detail.additional_properties = d
        return review_finding_detail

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
