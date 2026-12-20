from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GrantSubjectType0")


@_attrs_define
class GrantSubjectType0:
    """
    Attributes:
        github_user_id (int):
        kind (Literal['USER']):
    """

    github_user_id: int
    kind: Literal["USER"]

    def to_dict(self) -> dict[str, Any]:
        github_user_id = self.github_user_id

        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "github_user_id": github_user_id,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_user_id = d.pop("github_user_id")

        kind = cast(Literal["USER"], d.pop("kind"))
        if kind != "USER":
            raise ValueError(f"kind must match const 'USER', got '{kind}'")

        grant_subject_type_0 = cls(
            github_user_id=github_user_id,
            kind=kind,
        )

        return grant_subject_type_0
