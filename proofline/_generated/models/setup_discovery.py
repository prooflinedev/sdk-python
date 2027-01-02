from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.discovered_repository import DiscoveredRepository
    from ..models.rescan_window import RescanWindow


T = TypeVar("T", bound="SetupDiscovery")


@_attrs_define
class SetupDiscovery:
    """
    Attributes:
        repositories (list[DiscoveredRepository]): The repositories the approving administrator can read, by path.
        repositories_truncated (bool): More repositories matched; narrow the read with `query`.
        repositories_unchecked (bool): The provider did not answer for at least one repository, which this
             answer leaves out.
        rescan (RescanWindow):
    """

    repositories: list[DiscoveredRepository]
    repositories_truncated: bool
    repositories_unchecked: bool
    rescan: RescanWindow
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repositories = []
        for repositories_item_data in self.repositories:
            repositories_item = repositories_item_data.to_dict()
            repositories.append(repositories_item)

        repositories_truncated = self.repositories_truncated

        repositories_unchecked = self.repositories_unchecked

        rescan = self.rescan.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "repositories": repositories,
                "repositories_truncated": repositories_truncated,
                "repositories_unchecked": repositories_unchecked,
                "rescan": rescan,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_repository import DiscoveredRepository  # noqa: PLC0415
        from ..models.rescan_window import RescanWindow  # noqa: PLC0415

        d = dict(src_dict)
        repositories = []
        _repositories = d.pop("repositories")
        for repositories_item_data in _repositories:
            repositories_item = DiscoveredRepository.from_dict(repositories_item_data)

            repositories.append(repositories_item)

        repositories_truncated = d.pop("repositories_truncated")

        repositories_unchecked = d.pop("repositories_unchecked")

        rescan = RescanWindow.from_dict(d.pop("rescan"))

        setup_discovery = cls(
            repositories=repositories,
            repositories_truncated=repositories_truncated,
            repositories_unchecked=repositories_unchecked,
            rescan=rescan,
        )

        setup_discovery.additional_properties = d
        return setup_discovery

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
