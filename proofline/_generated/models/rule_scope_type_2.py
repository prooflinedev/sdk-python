from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RuleScopeType2")


@_attrs_define
class RuleScopeType2:
    """A GitHub team, by its stable id. Its rule's team match decides which
    changed files the rule governs.

       Attributes:
           github_team_id (int):
           kind (Literal['TEAM']):
    """

    github_team_id: int
    kind: Literal["TEAM"]

    def to_dict(self) -> dict[str, Any]:
        github_team_id = self.github_team_id

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "github_team_id": github_team_id,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_team_id = d.pop("github_team_id")

        kind = cast(Literal["TEAM"], d.pop("kind"))
        if kind != "TEAM":
            raise ValueError(f"kind must match const 'TEAM', got '{kind}'")

        rule_scope_type_2 = cls(
            github_team_id=github_team_id,
            kind=kind,
        )

        return rule_scope_type_2
