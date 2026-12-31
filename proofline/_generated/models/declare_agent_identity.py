from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeclareAgentIdentity")


@_attrs_define
class DeclareAgentIdentity:
    """
    Attributes:
        active (bool): `false` retires an identity. The retired revision stays in history.
        expected_revision (int):
        kind (Literal['GITHUB_ACCOUNT'] | Literal['GITHUB_APP'] | Literal['GITLAB_USER'] | Literal['TRAILER_ADDRESS']):
            How an agent identity is recognized. Logins and names never are.
        label (str):
        value (str):
    """

    active: bool
    expected_revision: int
    kind: (
        Literal["GITHUB_ACCOUNT"]
        | Literal["GITHUB_APP"]
        | Literal["GITLAB_USER"]
        | Literal["TRAILER_ADDRESS"]
    )
    label: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        expected_revision = self.expected_revision

        kind: (
            Literal["GITHUB_ACCOUNT"]
            | Literal["GITHUB_APP"]
            | Literal["GITLAB_USER"]
            | Literal["TRAILER_ADDRESS"]
        )
        kind = self.kind

        label = self.label

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "active": active,
                "expected_revision": expected_revision,
                "kind": kind,
                "label": label,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        expected_revision = d.pop("expected_revision")

        def _parse_kind(
            data: object,
        ) -> (
            Literal["GITHUB_ACCOUNT"]
            | Literal["GITHUB_APP"]
            | Literal["GITLAB_USER"]
            | Literal["TRAILER_ADDRESS"]
        ):
            try:
                if not (type(data) is str and data == "GITHUB_ACCOUNT"):
                    raise TypeError()
                componentsschemas_agent_identity_kind_type_0 = cast(Literal["GITHUB_ACCOUNT"], data)
                if componentsschemas_agent_identity_kind_type_0 != "GITHUB_ACCOUNT":
                    raise ValueError(
                        f"/components/schemas/AgentIdentityKind_type_0 must match const 'GITHUB_ACCOUNT', got '{componentsschemas_agent_identity_kind_type_0}'"
                    )
                return componentsschemas_agent_identity_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GITHUB_APP"):
                    raise TypeError()
                componentsschemas_agent_identity_kind_type_1 = cast(Literal["GITHUB_APP"], data)
                if componentsschemas_agent_identity_kind_type_1 != "GITHUB_APP":
                    raise ValueError(
                        f"/components/schemas/AgentIdentityKind_type_1 must match const 'GITHUB_APP', got '{componentsschemas_agent_identity_kind_type_1}'"
                    )
                return componentsschemas_agent_identity_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "TRAILER_ADDRESS"):
                    raise TypeError()
                componentsschemas_agent_identity_kind_type_2 = cast(
                    Literal["TRAILER_ADDRESS"], data
                )
                if componentsschemas_agent_identity_kind_type_2 != "TRAILER_ADDRESS":
                    raise ValueError(
                        f"/components/schemas/AgentIdentityKind_type_2 must match const 'TRAILER_ADDRESS', got '{componentsschemas_agent_identity_kind_type_2}'"
                    )
                return componentsschemas_agent_identity_kind_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "GITLAB_USER"):
                raise TypeError()
            componentsschemas_agent_identity_kind_type_3 = cast(Literal["GITLAB_USER"], data)
            if componentsschemas_agent_identity_kind_type_3 != "GITLAB_USER":
                raise ValueError(
                    f"/components/schemas/AgentIdentityKind_type_3 must match const 'GITLAB_USER', got '{componentsschemas_agent_identity_kind_type_3}'"
                )
            return componentsschemas_agent_identity_kind_type_3

        kind = _parse_kind(d.pop("kind"))

        label = d.pop("label")

        value = d.pop("value")

        declare_agent_identity = cls(
            active=active,
            expected_revision=expected_revision,
            kind=kind,
            label=label,
            value=value,
        )

        return declare_agent_identity
