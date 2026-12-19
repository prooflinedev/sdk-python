from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="Member")


@_attrs_define
class Member:
    """One repository of a cluster revision, by stable ID. A repository name is
    display metadata and never part of a revision.

       Attributes:
           repository_id (UUID):
           role (Literal['CONSUMER'] | Literal['PEER'] | Literal['PROVIDER']): How a member relates to the other
               repositories of its cluster.
    """

    repository_id: UUID
    role: Literal["CONSUMER"] | Literal["PEER"] | Literal["PROVIDER"]

    def to_dict(self) -> dict[str, Any]:
        repository_id = str(self.repository_id)

        role: Literal["CONSUMER"] | Literal["PEER"] | Literal["PROVIDER"]
        role = self.role

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "repository_id": repository_id,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        repository_id = UUID(d.pop("repository_id"))

        def _parse_role(
            data: object,
        ) -> Literal["CONSUMER"] | Literal["PEER"] | Literal["PROVIDER"]:
            try:
                if not (type(data) is str and data == "CONSUMER"):
                    raise TypeError()
                componentsschemas_member_role_type_0 = cast(Literal["CONSUMER"], data)
                if componentsschemas_member_role_type_0 != "CONSUMER":
                    raise ValueError(
                        f"/components/schemas/MemberRole_type_0 must match const 'CONSUMER', got '{componentsschemas_member_role_type_0}'"
                    )
                return componentsschemas_member_role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PROVIDER"):
                    raise TypeError()
                componentsschemas_member_role_type_1 = cast(Literal["PROVIDER"], data)
                if componentsschemas_member_role_type_1 != "PROVIDER":
                    raise ValueError(
                        f"/components/schemas/MemberRole_type_1 must match const 'PROVIDER', got '{componentsschemas_member_role_type_1}'"
                    )
                return componentsschemas_member_role_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "PEER"):
                raise TypeError()
            componentsschemas_member_role_type_2 = cast(Literal["PEER"], data)
            if componentsschemas_member_role_type_2 != "PEER":
                raise ValueError(
                    f"/components/schemas/MemberRole_type_2 must match const 'PEER', got '{componentsschemas_member_role_type_2}'"
                )
            return componentsschemas_member_role_type_2

        role = _parse_role(d.pop("role"))

        member = cls(
            repository_id=repository_id,
            role=role,
        )

        return member
