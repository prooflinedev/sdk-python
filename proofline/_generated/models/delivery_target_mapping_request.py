from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DeliveryTargetMappingRequest")


@_attrs_define
class DeliveryTargetMappingRequest:
    """The corrected GitHub Actions mapping of one delivery target.

    Attributes:
        expected_revision (int): The delivery-configuration revision this correction was made from.
        workflow_only (bool): True observes the repository's workflow runs and selects no GitHub Environment.
        deployment_environment (None | str | Unset): The GitHub Environment to observe. Required when `workflow_only` is
            false.
        release_label (None | str | Unset): The environment's name in release records. Required when `workflow_only` is
            false.
    """

    expected_revision: int
    workflow_only: bool
    deployment_environment: None | str | Unset = UNSET
    release_label: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expected_revision = self.expected_revision

        workflow_only = self.workflow_only

        deployment_environment: None | str | Unset
        if isinstance(self.deployment_environment, Unset):
            deployment_environment = UNSET
        else:
            deployment_environment = self.deployment_environment

        release_label: None | str | Unset
        if isinstance(self.release_label, Unset):
            release_label = UNSET
        else:
            release_label = self.release_label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_revision": expected_revision,
                "workflow_only": workflow_only,
            }
        )
        if deployment_environment is not UNSET:
            field_dict["deployment_environment"] = deployment_environment
        if release_label is not UNSET:
            field_dict["release_label"] = release_label

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_revision = d.pop("expected_revision")

        workflow_only = d.pop("workflow_only")

        def _parse_deployment_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        deployment_environment = _parse_deployment_environment(
            d.pop("deployment_environment", UNSET)
        )

        def _parse_release_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        release_label = _parse_release_label(d.pop("release_label", UNSET))

        delivery_target_mapping_request = cls(
            expected_revision=expected_revision,
            workflow_only=workflow_only,
            deployment_environment=deployment_environment,
            release_label=release_label,
        )

        return delivery_target_mapping_request
