from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigurationSchemaSettingsItem")


@_attrs_define
class ConfigurationSchemaSettingsItem:
    """
    Attributes:
        private_beta (str | Unset): Feature key for changes that require private beta admission. The plan checks the
            proposed change and the organization's current admission. The document property carries the same key in
            `x-proofline-private-beta`.
    """

    private_beta: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        private_beta = self.private_beta

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if private_beta is not UNSET:
            field_dict["private_beta"] = private_beta

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        private_beta = d.pop("private_beta", UNSET)

        configuration_schema_settings_item = cls(
            private_beta=private_beta,
        )

        configuration_schema_settings_item.additional_properties = d
        return configuration_schema_settings_item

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
