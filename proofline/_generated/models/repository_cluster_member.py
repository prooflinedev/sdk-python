from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RepositoryClusterMember")


@_attrs_define
class RepositoryClusterMember:
    """One repository of the cluster's current revision.

    Attributes:
        repository_id (UUID): The repository's stable ID. A stored member conveys no current
             repository access and may name a repository since transferred.
        role (Literal['consumer'] | Literal['peer'] | Literal['provider']): How a member relates to the other
            repositories of its cluster.
    """

    repository_id: UUID
    role: Literal["consumer"] | Literal["peer"] | Literal["provider"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        repository_id = str(self.repository_id)

        role: Literal["consumer"] | Literal["peer"] | Literal["provider"]
        role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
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
        ) -> Literal["consumer"] | Literal["peer"] | Literal["provider"]:
            try:
                if not (type(data) is str and data == "consumer"):
                    raise TypeError()
                componentsschemas_repository_cluster_role_type_0 = cast(Literal["consumer"], data)
                if componentsschemas_repository_cluster_role_type_0 != "consumer":
                    raise ValueError(
                        f"/components/schemas/RepositoryClusterRole_type_0 must match const 'consumer', got '{componentsschemas_repository_cluster_role_type_0}'"
                    )
                return componentsschemas_repository_cluster_role_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "provider"):
                    raise TypeError()
                componentsschemas_repository_cluster_role_type_1 = cast(Literal["provider"], data)
                if componentsschemas_repository_cluster_role_type_1 != "provider":
                    raise ValueError(
                        f"/components/schemas/RepositoryClusterRole_type_1 must match const 'provider', got '{componentsschemas_repository_cluster_role_type_1}'"
                    )
                return componentsschemas_repository_cluster_role_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "peer"):
                raise TypeError()
            componentsschemas_repository_cluster_role_type_2 = cast(Literal["peer"], data)
            if componentsschemas_repository_cluster_role_type_2 != "peer":
                raise ValueError(
                    f"/components/schemas/RepositoryClusterRole_type_2 must match const 'peer', got '{componentsschemas_repository_cluster_role_type_2}'"
                )
            return componentsschemas_repository_cluster_role_type_2

        role = _parse_role(d.pop("role"))

        repository_cluster_member = cls(
            repository_id=repository_id,
            role=role,
        )

        repository_cluster_member.additional_properties = d
        return repository_cluster_member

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
