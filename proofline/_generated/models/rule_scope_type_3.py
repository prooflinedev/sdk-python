from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="RuleScopeType3")


@_attrs_define
class RuleScopeType3:
    """
    Attributes:
        kind (Literal['REPOSITORY']):
        repository_id (UUID):
    """

    kind: Literal["REPOSITORY"]
    repository_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        repository_id = str(self.repository_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "repository_id": repository_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["REPOSITORY"], d.pop("kind"))
        if kind != "REPOSITORY":
            raise ValueError(f"kind must match const 'REPOSITORY', got '{kind}'")

        repository_id = UUID(d.pop("repository_id"))

        rule_scope_type_3 = cls(
            kind=kind,
            repository_id=repository_id,
        )

        return rule_scope_type_3
