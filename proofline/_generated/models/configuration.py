from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="Configuration")


@_attrs_define
class Configuration:
    """One configuration read.

    Attributes:
        effective (Any): The effective value of each setting.
        overrides (Any): The target layer's saved overrides by setting key.
        revision (str): The opaque revision of this read. Send it quoted as `If-Match` on a
             write; a read without `explain` also returns it as the `ETag`.
        explain (Any | Unset): With `explain=true`: each setting's effective value and its source. A
             source names a layer, revision and author, or a file, commit and line.
             Recorded document provenance includes `author_display_name` (falling
             back to the author's login) and the RFC 3339 `written_at` timestamp.
    """

    effective: Any
    overrides: Any
    revision: str
    explain: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        effective = self.effective

        overrides = self.overrides

        revision = self.revision

        explain = self.explain

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "effective": effective,
                "overrides": overrides,
                "revision": revision,
            }
        )
        if explain is not UNSET:
            field_dict["explain"] = explain

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        effective = d.pop("effective")

        overrides = d.pop("overrides")

        revision = d.pop("revision")

        explain = d.pop("explain", UNSET)

        configuration = cls(
            effective=effective,
            overrides=overrides,
            revision=revision,
            explain=explain,
        )

        configuration.additional_properties = d
        return configuration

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
