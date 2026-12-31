from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gcp_inventory_region import GcpInventoryRegion

T = TypeVar("T", bound="PutDeliveryConfigurationV2GcpInventoryRegions")


@_attrs_define
class PutDeliveryConfigurationV2GcpInventoryRegions:
    """One to eight regions per Google Cloud inventory adapter, keyed by adapter ID."""

    additional_properties: dict[str, list[GcpInventoryRegion]] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = []
            for additional_property_item_data in prop:
                additional_property_item = additional_property_item_data.value
                field_dict[prop_name].append(additional_property_item)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        put_delivery_configuration_v2_gcp_inventory_regions = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = []
            _additional_property = prop_dict
            for additional_property_item_data in _additional_property:
                additional_property_item = GcpInventoryRegion(additional_property_item_data)

                additional_property.append(additional_property_item)

            additional_properties[prop_name] = additional_property

        put_delivery_configuration_v2_gcp_inventory_regions.additional_properties = (
            additional_properties
        )
        return put_delivery_configuration_v2_gcp_inventory_regions

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> list[GcpInventoryRegion]:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: list[GcpInventoryRegion]) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
