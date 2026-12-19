from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="RuleScopeType1")


@_attrs_define
class RuleScopeType1:
    """
    Attributes:
        environment_id (UUID):
        kind (Literal['ENVIRONMENT']):
    """

    environment_id: UUID
    kind: Literal["ENVIRONMENT"]

    def to_dict(self) -> dict[str, Any]:
        environment_id = str(self.environment_id)

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        environment_id = UUID(d.pop("environment_id"))

        kind = cast(Literal["ENVIRONMENT"], d.pop("kind"))
        if kind != "ENVIRONMENT":
            raise ValueError(f"kind must match const 'ENVIRONMENT', got '{kind}'")

        rule_scope_type_1 = cls(
            environment_id=environment_id,
            kind=kind,
        )

        return rule_scope_type_1
