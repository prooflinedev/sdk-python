from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RepositoryChoice")


@_attrs_define
class RepositoryChoice:
    """One repository an administrator can choose. Internal IDs only; GitHub's
    numeric IDs stay server-side.

       Attributes:
           allowed (bool):
           available (bool): Whether an administrator can allow the repository now: it is linked,
                not archived, and served by a connected Proofline App installation of
                this organization's. An allowed repository that is not available is
                never read, and an available one is read only while the saved
                allowlist names the installation that serves it now.
           full_name (str): Display metadata; selection resolves through `id`.
           id (UUID):
           private (bool):
    """

    allowed: bool
    available: bool
    full_name: str
    id: UUID
    private: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowed = self.allowed

        available = self.available

        full_name = self.full_name

        id = str(self.id)

        private = self.private

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allowed": allowed,
                "available": available,
                "full_name": full_name,
                "id": id,
                "private": private,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        allowed = d.pop("allowed")

        available = d.pop("available")

        full_name = d.pop("full_name")

        id = UUID(d.pop("id"))

        private = d.pop("private")

        repository_choice = cls(
            allowed=allowed,
            available=available,
            full_name=full_name,
            id=id,
            private=private,
        )

        repository_choice.additional_properties = d
        return repository_choice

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
