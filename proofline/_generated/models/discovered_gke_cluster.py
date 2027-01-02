from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.discovered_text import DiscoveredText


T = TypeVar("T", bound="DiscoveredGkeCluster")


@_attrs_define
class DiscoveredGkeCluster:
    """
    Attributes:
        name (DiscoveredText): Text a repository or its provider supplied.
        workflows (list[DiscoveredText]):
        location (DiscoveredText | None | Unset):
        project_id (DiscoveredText | None | Unset):
    """

    name: DiscoveredText
    workflows: list[DiscoveredText]
    location: DiscoveredText | None | Unset = UNSET
    project_id: DiscoveredText | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415

        name = self.name.to_dict()

        workflows = []
        for workflows_item_data in self.workflows:
            workflows_item = workflows_item_data.to_dict()
            workflows.append(workflows_item)

        location: dict[str, Any] | None | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        elif isinstance(self.location, DiscoveredText):
            location = self.location.to_dict()
        else:
            location = self.location

        project_id: dict[str, Any] | None | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        elif isinstance(self.project_id, DiscoveredText):
            project_id = self.project_id.to_dict()
        else:
            project_id = self.project_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "workflows": workflows,
            }
        )
        if location is not UNSET:
            field_dict["location"] = location
        if project_id is not UNSET:
            field_dict["project_id"] = project_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415

        d = dict(src_dict)
        name = DiscoveredText.from_dict(d.pop("name"))

        workflows = []
        _workflows = d.pop("workflows")
        for workflows_item_data in _workflows:
            workflows_item = DiscoveredText.from_dict(workflows_item_data)

            workflows.append(workflows_item)

        def _parse_location(data: object) -> DiscoveredText | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                location_type_0 = DiscoveredText.from_dict(data)

                return location_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveredText | None | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        def _parse_project_id(data: object) -> DiscoveredText | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                project_id_type_0 = DiscoveredText.from_dict(data)

                return project_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DiscoveredText | None | Unset, data)

        project_id = _parse_project_id(d.pop("project_id", UNSET))

        discovered_gke_cluster = cls(
            name=name,
            workflows=workflows,
            location=location,
            project_id=project_id,
        )

        discovered_gke_cluster.additional_properties = d
        return discovered_gke_cluster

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
