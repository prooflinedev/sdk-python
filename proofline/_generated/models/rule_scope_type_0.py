from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RuleScopeType0")


@_attrs_define
class RuleScopeType0:
    """
    Attributes:
        kind (Literal['ORGANIZATION']):
    """

    kind: Literal["ORGANIZATION"]

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["ORGANIZATION"], d.pop("kind"))
        if kind != "ORGANIZATION":
            raise ValueError(f"kind must match const 'ORGANIZATION', got '{kind}'")

        rule_scope_type_0 = cls(
            kind=kind,
        )

        return rule_scope_type_0
