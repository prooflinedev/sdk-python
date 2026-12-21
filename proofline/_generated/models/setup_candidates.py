from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.setup_deployment_candidate import SetupDeploymentCandidate
    from ..models.setup_repository_candidate import SetupRepositoryCandidate


T = TypeVar("T", bound="SetupCandidates")


@_attrs_define
class SetupCandidates:
    """
    Attributes:
        deployments (list[SetupDeploymentCandidate]):
        deployments_truncated (bool):
        repositories (list[SetupRepositoryCandidate]):
        repositories_truncated (bool):
    """

    deployments: list[SetupDeploymentCandidate]
    deployments_truncated: bool
    repositories: list[SetupRepositoryCandidate]
    repositories_truncated: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployments = []
        for deployments_item_data in self.deployments:
            deployments_item = deployments_item_data.to_dict()
            deployments.append(deployments_item)

        deployments_truncated = self.deployments_truncated

        repositories = []
        for repositories_item_data in self.repositories:
            repositories_item = repositories_item_data.to_dict()
            repositories.append(repositories_item)

        repositories_truncated = self.repositories_truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deployments": deployments,
                "deployments_truncated": deployments_truncated,
                "repositories": repositories,
                "repositories_truncated": repositories_truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_deployment_candidate import SetupDeploymentCandidate  # noqa: PLC0415
        from ..models.setup_repository_candidate import SetupRepositoryCandidate  # noqa: PLC0415

        d = dict(src_dict)
        deployments = []
        _deployments = d.pop("deployments")
        for deployments_item_data in _deployments:
            deployments_item = SetupDeploymentCandidate.from_dict(deployments_item_data)

            deployments.append(deployments_item)

        deployments_truncated = d.pop("deployments_truncated")

        repositories = []
        _repositories = d.pop("repositories")
        for repositories_item_data in _repositories:
            repositories_item = SetupRepositoryCandidate.from_dict(repositories_item_data)

            repositories.append(repositories_item)

        repositories_truncated = d.pop("repositories_truncated")

        setup_candidates = cls(
            deployments=deployments,
            deployments_truncated=deployments_truncated,
            repositories=repositories,
            repositories_truncated=repositories_truncated,
        )

        setup_candidates.additional_properties = d
        return setup_candidates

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
