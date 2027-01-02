from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.discovered_text import DiscoveredText


T = TypeVar("T", bound="DiscoveredAwsAccount")


@_attrs_define
class DiscoveredAwsAccount:
    """
    Attributes:
        account_id (DiscoveredText): Text a repository or its provider supplied.
        delivery (bool): Whether a workflow deploys an application there, rather than only
             infrastructure or an image.
        environments (list[DiscoveredText]): The environments whose workflow jobs use the account.
        regions (list[DiscoveredText]):
    """

    account_id: DiscoveredText
    delivery: bool
    environments: list[DiscoveredText]
    regions: list[DiscoveredText]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id.to_dict()

        delivery = self.delivery

        environments = []
        for environments_item_data in self.environments:
            environments_item = environments_item_data.to_dict()
            environments.append(environments_item)

        regions = []
        for regions_item_data in self.regions:
            regions_item = regions_item_data.to_dict()
            regions.append(regions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "delivery": delivery,
                "environments": environments,
                "regions": regions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415

        d = dict(src_dict)
        account_id = DiscoveredText.from_dict(d.pop("account_id"))

        delivery = d.pop("delivery")

        environments = []
        _environments = d.pop("environments")
        for environments_item_data in _environments:
            environments_item = DiscoveredText.from_dict(environments_item_data)

            environments.append(environments_item)

        regions = []
        _regions = d.pop("regions")
        for regions_item_data in _regions:
            regions_item = DiscoveredText.from_dict(regions_item_data)

            regions.append(regions_item)

        discovered_aws_account = cls(
            account_id=account_id,
            delivery=delivery,
            environments=environments,
            regions=regions,
        )

        discovered_aws_account.additional_properties = d
        return discovered_aws_account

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
