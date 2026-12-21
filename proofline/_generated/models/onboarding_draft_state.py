from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.protection import Protection
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.rds_region_verification import RdsRegionVerification


T = TypeVar("T", bound="OnboardingDraftState")


@_attrs_define
class OnboardingDraftState:
    """The three lanes that make an environment reviewable, as one value. Every
    surface reads these rather than asking the database the same question in
    its own words.

       Attributes:
           binding_ready (bool):
           cloud_ready (bool):
           draft_id (UUID):
           evidence_ready (bool): Evidence is ready when the environment is `READY`, both other lanes
                are satisfied and, under Kian authority, Kian's inventory is ready.
           protection (Protection): Where GitHub deployment protection stands for one draft.

                There is no current provider-rule verifier on this surface, so a draft
                that asked for protection reads `Unverified` and never `Verified`: intent,
                a local toggle and historical activity are none of them proof.
           ready (bool):
           environment_id (None | Unset | UUID):
           issue (None | str | Unset): The first open blocker's sentence, in lane order. The whole list is on
                the response as `blockers`; this field stays for the clients that read
                one sentence per draft.
           rds_region_verification (None | RdsRegionVerification | Unset): Status of the regional `rds:DescribeDBInstances`
               check. Absent when the draft names no RDS instances in a region.
    """

    binding_ready: bool
    cloud_ready: bool
    draft_id: UUID
    evidence_ready: bool
    protection: Protection
    ready: bool
    environment_id: None | Unset | UUID = UNSET
    issue: None | str | Unset = UNSET
    rds_region_verification: None | RdsRegionVerification | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.rds_region_verification import RdsRegionVerification  # noqa: PLC0415

        binding_ready = self.binding_ready

        cloud_ready = self.cloud_ready

        draft_id = str(self.draft_id)

        evidence_ready = self.evidence_ready

        protection = self.protection.value

        ready = self.ready

        environment_id: None | str | Unset
        if isinstance(self.environment_id, Unset):
            environment_id = UNSET
        elif isinstance(self.environment_id, UUID):
            environment_id = str(self.environment_id)
        else:
            environment_id = self.environment_id

        issue: None | str | Unset
        if isinstance(self.issue, Unset):
            issue = UNSET
        else:
            issue = self.issue

        rds_region_verification: dict[str, Any] | None | Unset
        if isinstance(self.rds_region_verification, Unset):
            rds_region_verification = UNSET
        elif isinstance(self.rds_region_verification, RdsRegionVerification):
            rds_region_verification = self.rds_region_verification.to_dict()
        else:
            rds_region_verification = self.rds_region_verification

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "binding_ready": binding_ready,
                "cloud_ready": cloud_ready,
                "draft_id": draft_id,
                "evidence_ready": evidence_ready,
                "protection": protection,
                "ready": ready,
            }
        )
        if environment_id is not UNSET:
            field_dict["environment_id"] = environment_id
        if issue is not UNSET:
            field_dict["issue"] = issue
        if rds_region_verification is not UNSET:
            field_dict["rds_region_verification"] = rds_region_verification

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rds_region_verification import RdsRegionVerification  # noqa: PLC0415

        d = dict(src_dict)
        binding_ready = d.pop("binding_ready")

        cloud_ready = d.pop("cloud_ready")

        draft_id = UUID(d.pop("draft_id"))

        evidence_ready = d.pop("evidence_ready")

        protection = Protection(d.pop("protection"))

        ready = d.pop("ready")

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

        def _parse_issue(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        issue = _parse_issue(d.pop("issue", UNSET))

        def _parse_rds_region_verification(data: object) -> None | RdsRegionVerification | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rds_region_verification_type_0 = RdsRegionVerification.from_dict(data)

                return rds_region_verification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RdsRegionVerification | Unset, data)

        rds_region_verification = _parse_rds_region_verification(
            d.pop("rds_region_verification", UNSET)
        )

        onboarding_draft_state = cls(
            binding_ready=binding_ready,
            cloud_ready=cloud_ready,
            draft_id=draft_id,
            evidence_ready=evidence_ready,
            protection=protection,
            ready=ready,
            environment_id=environment_id,
            issue=issue,
            rds_region_verification=rds_region_verification,
        )

        onboarding_draft_state.additional_properties = d
        return onboarding_draft_state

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
