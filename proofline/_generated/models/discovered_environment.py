from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.environment_source import EnvironmentSource

if TYPE_CHECKING:
    from ..models.discovered_text import DiscoveredText


T = TypeVar("T", bound="DiscoveredEnvironment")


@_attrs_define
class DiscoveredEnvironment:
    """
    Attributes:
        confirmable (bool): False for an unresolved expression, which names no environment.
        first_seen_at (datetime.datetime):
        name (DiscoveredText): Text a repository or its provider supplied.
        source (EnvironmentSource): Where Proofline read an environment's name.
    """

    confirmable: bool
    first_seen_at: datetime.datetime
    name: DiscoveredText
    source: EnvironmentSource
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        confirmable = self.confirmable

        first_seen_at = self.first_seen_at.isoformat()

        name = self.name.to_dict()

        source = self.source.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "confirmable": confirmable,
                "first_seen_at": first_seen_at,
                "name": name,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.discovered_text import DiscoveredText  # noqa: PLC0415

        d = dict(src_dict)
        confirmable = d.pop("confirmable")

        first_seen_at = datetime.datetime.fromisoformat(d.pop("first_seen_at"))

        name = DiscoveredText.from_dict(d.pop("name"))

        source = EnvironmentSource(d.pop("source"))

        discovered_environment = cls(
            confirmable=confirmable,
            first_seen_at=first_seen_at,
            name=name,
            source=source,
        )

        discovered_environment.additional_properties = d
        return discovered_environment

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
