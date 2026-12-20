from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.deployment_plan_selector_v2 import DeploymentPlanSelectorV2
    from ..models.release_artifact_selector_v2 import ReleaseArtifactSelectorV2


T = TypeVar("T", bound="DeliveryProviderBindingV2Type0")


@_attrs_define
class DeliveryProviderBindingV2Type0:
    """
    Attributes:
        delivery_target_id (UUID):
        deployment_environment (str):
        provider (Literal['GITHUB_ACTIONS']):
        deployment_plans (list[DeploymentPlanSelectorV2] | Unset):
        release_artifacts (list[ReleaseArtifactSelectorV2] | Unset):
    """

    delivery_target_id: UUID
    deployment_environment: str
    provider: Literal["GITHUB_ACTIONS"]
    deployment_plans: list[DeploymentPlanSelectorV2] | Unset = UNSET
    release_artifacts: list[ReleaseArtifactSelectorV2] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery_target_id = str(self.delivery_target_id)

        deployment_environment = self.deployment_environment

        provider = self.provider

        deployment_plans: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deployment_plans, Unset):
            deployment_plans = []
            for deployment_plans_item_data in self.deployment_plans:
                deployment_plans_item = deployment_plans_item_data.to_dict()
                deployment_plans.append(deployment_plans_item)

        release_artifacts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.release_artifacts, Unset):
            release_artifacts = []
            for release_artifacts_item_data in self.release_artifacts:
                release_artifacts_item = release_artifacts_item_data.to_dict()
                release_artifacts.append(release_artifacts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "delivery_target_id": delivery_target_id,
                "deployment_environment": deployment_environment,
                "provider": provider,
            }
        )
        if deployment_plans is not UNSET:
            field_dict["deployment_plans"] = deployment_plans
        if release_artifacts is not UNSET:
            field_dict["release_artifacts"] = release_artifacts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.deployment_plan_selector_v2 import DeploymentPlanSelectorV2  # noqa: PLC0415
        from ..models.release_artifact_selector_v2 import ReleaseArtifactSelectorV2  # noqa: PLC0415

        d = dict(src_dict)
        delivery_target_id = UUID(d.pop("delivery_target_id"))

        deployment_environment = d.pop("deployment_environment")

        provider = cast(Literal["GITHUB_ACTIONS"], d.pop("provider"))
        if provider != "GITHUB_ACTIONS":
            raise ValueError(f"provider must match const 'GITHUB_ACTIONS', got '{provider}'")

        _deployment_plans = d.pop("deployment_plans", UNSET)
        deployment_plans: list[DeploymentPlanSelectorV2] | Unset = UNSET
        if _deployment_plans is not UNSET:
            deployment_plans = []
            for deployment_plans_item_data in _deployment_plans:
                deployment_plans_item = DeploymentPlanSelectorV2.from_dict(
                    deployment_plans_item_data
                )

                deployment_plans.append(deployment_plans_item)

        _release_artifacts = d.pop("release_artifacts", UNSET)
        release_artifacts: list[ReleaseArtifactSelectorV2] | Unset = UNSET
        if _release_artifacts is not UNSET:
            release_artifacts = []
            for release_artifacts_item_data in _release_artifacts:
                release_artifacts_item = ReleaseArtifactSelectorV2.from_dict(
                    release_artifacts_item_data
                )

                release_artifacts.append(release_artifacts_item)

        delivery_provider_binding_v2_type_0 = cls(
            delivery_target_id=delivery_target_id,
            deployment_environment=deployment_environment,
            provider=provider,
            deployment_plans=deployment_plans,
            release_artifacts=release_artifacts,
        )

        delivery_provider_binding_v2_type_0.additional_properties = d
        return delivery_provider_binding_v2_type_0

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
