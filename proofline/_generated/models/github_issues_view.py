from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.repository_choice import RepositoryChoice


T = TypeVar("T", bound="GithubIssuesView")


@_attrs_define
class GithubIssuesView:
    """
    Attributes:
        can_edit (bool): Whether the caller may change these settings.
        enabled (bool): Whether reviews read the issues their pull requests name in the
             allowlisted repositories.
        repositories (list[RepositoryChoice]):
    """

    can_edit: bool
    enabled: bool
    repositories: list[RepositoryChoice]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        can_edit = self.can_edit

        enabled = self.enabled

        repositories = []
        for repositories_item_data in self.repositories:
            repositories_item = repositories_item_data.to_dict()
            repositories.append(repositories_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "can_edit": can_edit,
                "enabled": enabled,
                "repositories": repositories,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.repository_choice import RepositoryChoice  # noqa: PLC0415

        d = dict(src_dict)
        can_edit = d.pop("can_edit")

        enabled = d.pop("enabled")

        repositories = []
        _repositories = d.pop("repositories")
        for repositories_item_data in _repositories:
            repositories_item = RepositoryChoice.from_dict(repositories_item_data)

            repositories.append(repositories_item)

        github_issues_view = cls(
            can_edit=can_edit,
            enabled=enabled,
            repositories=repositories,
        )

        github_issues_view.additional_properties = d
        return github_issues_view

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
