from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SetupGapScopeType1")


@_attrs_define
class SetupGapScopeType1:
    """
    Attributes:
        full_name (str):
        kind (Literal['repository']):
        repository_id (UUID):
    """

    full_name: str
    kind: Literal["repository"]
    repository_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        full_name = self.full_name

        kind = self.kind

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "full_name": full_name,
                "kind": kind,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        full_name = d.pop("full_name")

        kind = cast(Literal["repository"], d.pop("kind"))
        if kind != "repository":
            raise ValueError(f"kind must match const 'repository', got '{kind}'")

        repository_id = UUID(d.pop("repository_id"))

        setup_gap_scope_type_1 = cls(
            full_name=full_name,
            kind=kind,
            repository_id=repository_id,
        )

        setup_gap_scope_type_1.additional_properties = d
        return setup_gap_scope_type_1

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
