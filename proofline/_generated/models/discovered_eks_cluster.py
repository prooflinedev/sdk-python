from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.discovered_text import DiscoveredText


T = TypeVar("T", bound="DiscoveredEksCluster")


@_attrs_define
class DiscoveredEksCluster:
    """
    Attributes:
        account_ids (list[DiscoveredText]):
        name (DiscoveredText): Text a repository or its provider supplied.
        namespaces (list[DiscoveredText]):
        regions (list[DiscoveredText]):
        workflows (list[DiscoveredText]):
    """

    account_ids: list[DiscoveredText]
    name: DiscoveredText
    namespaces: list[DiscoveredText]
    regions: list[DiscoveredText]
    workflows: list[DiscoveredText]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_ids = []
        for account_ids_item_data in self.account_ids:
            account_ids_item = account_ids_item_data.to_dict()
            account_ids.append(account_ids_item)

        name = self.name.to_dict()

        namespaces = []
        for namespaces_item_data in self.namespaces:
            namespaces_item = namespaces_item_data.to_dict()
            namespaces.append(namespaces_item)

        regions = []
        for regions_item_data in self.regions:
            regions_item = regions_item_data.to_dict()
            regions.append(regions_item)

        workflows = []
        for workflows_item_data in self.workflows:
            workflows_item = workflows_item_data.to_dict()
            workflows.append(workflows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_ids": account_ids,
                "name": name,
                "namespaces": namespaces,
                "regions": regions,
                "workflows": workflows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415

        d = dict(src_dict)
        account_ids = []
        _account_ids = d.pop("account_ids")
        for account_ids_item_data in _account_ids:
            account_ids_item = DiscoveredText.from_dict(account_ids_item_data)

            account_ids.append(account_ids_item)

        name = DiscoveredText.from_dict(d.pop("name"))

        namespaces = []
        _namespaces = d.pop("namespaces")
        for namespaces_item_data in _namespaces:
            namespaces_item = DiscoveredText.from_dict(namespaces_item_data)

            namespaces.append(namespaces_item)

        regions = []
        _regions = d.pop("regions")
        for regions_item_data in _regions:
            regions_item = DiscoveredText.from_dict(regions_item_data)

            regions.append(regions_item)

        workflows = []
        _workflows = d.pop("workflows")
        for workflows_item_data in _workflows:
            workflows_item = DiscoveredText.from_dict(workflows_item_data)

            workflows.append(workflows_item)

        discovered_eks_cluster = cls(
            account_ids=account_ids,
            name=name,
            namespaces=namespaces,
            regions=regions,
            workflows=workflows,
        )

        discovered_eks_cluster.additional_properties = d
        return discovered_eks_cluster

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
