from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BoundRepository")


@_attrs_define
class BoundRepository:
    """
    Attributes:
        environment_names (list[str]):
        full_name (str):
        participation (str):
        provider (str): Recorded source provider (`github`, `gitlab`, etc.).
        provider_host (str): Recorded source host (`github.com`, `gitlab.com`, or an enterprise host).
        repository_id (UUID):
    """

    environment_names: list[str]
    full_name: str
    participation: str
    provider: str
    provider_host: str
    repository_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        environment_names = self.environment_names

        full_name = self.full_name

        participation = self.participation

        provider = self.provider

        provider_host = self.provider_host

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment_names": environment_names,
                "full_name": full_name,
                "participation": participation,
                "provider": provider,
                "provider_host": provider_host,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment_names = cast(list[str], d.pop("environment_names"))

        full_name = d.pop("full_name")

        participation = d.pop("participation")

        provider = d.pop("provider")

        provider_host = d.pop("provider_host")

        repository_id = UUID(d.pop("repository_id"))

        bound_repository = cls(
            environment_names=environment_names,
            full_name=full_name,
            participation=participation,
            provider=provider,
            provider_host=provider_host,
            repository_id=repository_id,
        )

        bound_repository.additional_properties = d
        return bound_repository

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
