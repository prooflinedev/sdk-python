from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configuration_patch_set_type_0 import ConfigurationPatchSetType0


T = TypeVar("T", bound="ConfigurationPatch")


@_attrs_define
class ConfigurationPatch:
    """
    Attributes:
        set_ (ConfigurationPatchSetType0 | None | Unset): Registry keys to set at this layer.
        unset (list[str] | None | Unset): Overrides to remove so the layer inherits their values.
    """

    set_: ConfigurationPatchSetType0 | None | Unset = UNSET
    unset: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.configuration_patch_set_type_0 import ConfigurationPatchSetType0  # noqa: PLC0415

        set_: dict[str, Any] | None | Unset
        if isinstance(self.set_, Unset):
            set_ = UNSET
        elif isinstance(self.set_, ConfigurationPatchSetType0):
            set_ = self.set_.to_dict()
        else:
            set_ = self.set_

        unset: list[str] | None | Unset
        if isinstance(self.unset, Unset):
            unset = UNSET
        elif isinstance(self.unset, list):
            unset = self.unset

        else:
            unset = self.unset

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if set_ is not UNSET:
            field_dict["set"] = set_
        if unset is not UNSET:
            field_dict["unset"] = unset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configuration_patch_set_type_0 import ConfigurationPatchSetType0  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_set_(data: object) -> ConfigurationPatchSetType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                set_type_0 = ConfigurationPatchSetType0.from_dict(data)

                return set_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConfigurationPatchSetType0 | None | Unset, data)

        set_ = _parse_set_(d.pop("set", UNSET))

        def _parse_unset(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unset_type_0 = cast(list[str], data)

                return unset_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        unset = _parse_unset(d.pop("unset", UNSET))

        configuration_patch = cls(
            set_=set_,
            unset=unset,
        )

        return configuration_patch
