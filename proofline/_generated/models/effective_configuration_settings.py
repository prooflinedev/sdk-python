from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EffectiveConfigurationSettings")


@_attrs_define
class EffectiveConfigurationSettings:
    """By setting key: `value` and its `source`. A source has `layer`: `defaults`,
    `enterprise`, `organization`, `repository` or `file`. A stored layer adds
    `resource_id`, `revision` and `author`; a file adds `path`, `commit_sha`
    and the one-based `line`. `locked_by` is the layer whose lock holds the key
    and `file_owner` the pinned file line that declares it; a write to either
    is refused. `member_sources`, `inherited_from` and `redacted` are as the
    explained configuration read defines them.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        effective_configuration_settings = cls()

        effective_configuration_settings.additional_properties = d
        return effective_configuration_settings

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
