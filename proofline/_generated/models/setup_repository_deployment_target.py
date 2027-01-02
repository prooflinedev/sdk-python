from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_deployment_target_type_0 import SetupDeploymentTargetType0
    from ..models.setup_deployment_target_type_1 import SetupDeploymentTargetType1
    from ..models.setup_deployment_target_type_2 import SetupDeploymentTargetType2
    from ..models.setup_deployment_target_type_3 import SetupDeploymentTargetType3


T = TypeVar("T", bound="SetupRepositoryDeploymentTarget")


@_attrs_define
class SetupRepositoryDeploymentTarget:
    """
    Attributes:
        full_name (str): Full repository path (`owner/name` or full GitLab project path).
             Untrusted display text.
        repository_id (UUID):
        target (SetupDeploymentTargetType0 | SetupDeploymentTargetType1 | SetupDeploymentTargetType2 |
            SetupDeploymentTargetType3): Where a chosen repository deploys, as recorded during setup.

             Recording a target never marks any environment as checked and never alters
             repository review settings.
        updated_at (datetime.datetime | None | Unset): When the target was last persisted, or null for a legacy deferred
             repository read from `organization_onboarding_drafts`.
    """

    full_name: str
    repository_id: UUID
    target: (
        SetupDeploymentTargetType0
        | SetupDeploymentTargetType1
        | SetupDeploymentTargetType2
        | SetupDeploymentTargetType3
    )
    updated_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_deployment_target_type_0 import SetupDeploymentTargetType0  # noqa: PLC0415
        from ..models.setup_deployment_target_type_1 import SetupDeploymentTargetType1  # noqa: PLC0415
        from ..models.setup_deployment_target_type_2 import SetupDeploymentTargetType2  # noqa: PLC0415

        full_name = self.full_name

        repository_id = str(self.repository_id)

        target: dict[str, Any]
        if isinstance(self.target, SetupDeploymentTargetType0):
            target = self.target.to_dict()
        elif isinstance(self.target, SetupDeploymentTargetType1):
            target = self.target.to_dict()
        elif isinstance(self.target, SetupDeploymentTargetType2):
            target = self.target.to_dict()
        else:
            target = self.target.to_dict()

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "full_name": full_name,
                "repository_id": repository_id,
                "target": target,
            }
        )
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_deployment_target_type_0 import SetupDeploymentTargetType0  # noqa: PLC0415
        from ..models.setup_deployment_target_type_1 import SetupDeploymentTargetType1  # noqa: PLC0415
        from ..models.setup_deployment_target_type_2 import SetupDeploymentTargetType2  # noqa: PLC0415
        from ..models.setup_deployment_target_type_3 import SetupDeploymentTargetType3  # noqa: PLC0415

        d = dict(src_dict)
        full_name = d.pop("full_name")

        repository_id = UUID(d.pop("repository_id"))

        def _parse_target(
            data: object,
        ) -> (
            SetupDeploymentTargetType0
            | SetupDeploymentTargetType1
            | SetupDeploymentTargetType2
            | SetupDeploymentTargetType3
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_setup_deployment_target_type_0 = (
                    SetupDeploymentTargetType0.from_dict(data)
                )

                return componentsschemas_setup_deployment_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_setup_deployment_target_type_1 = (
                    SetupDeploymentTargetType1.from_dict(data)
                )

                return componentsschemas_setup_deployment_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_setup_deployment_target_type_2 = (
                    SetupDeploymentTargetType2.from_dict(data)
                )

                return componentsschemas_setup_deployment_target_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_setup_deployment_target_type_3 = SetupDeploymentTargetType3.from_dict(
                data
            )

            return componentsschemas_setup_deployment_target_type_3

        target = _parse_target(d.pop("target"))

        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updated_at", UNSET))

        setup_repository_deployment_target = cls(
            full_name=full_name,
            repository_id=repository_id,
            target=target,
            updated_at=updated_at,
        )

        setup_repository_deployment_target.additional_properties = d
        return setup_repository_deployment_target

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
