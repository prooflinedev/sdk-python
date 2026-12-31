from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AgentCatalogEntry")


@_attrs_define
class AgentCatalogEntry:
    """
    Attributes:
        evidence (str):
        kind (Literal['GITHUB_ACCOUNT'] | Literal['GITHUB_APP'] | Literal['GITLAB_USER'] | Literal['TRAILER_ADDRESS']):
            How an agent identity is recognized. Logins and names never are.
        label (str):
        value (str):
    """

    evidence: str
    kind: (
        Literal["GITHUB_ACCOUNT"]
        | Literal["GITHUB_APP"]
        | Literal["GITLAB_USER"]
        | Literal["TRAILER_ADDRESS"]
    )
    label: str
    value: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        evidence = self.evidence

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
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "evidence": evidence,
                "kind": kind,
                "label": label,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        evidence = d.pop("evidence")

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

        agent_catalog_entry = cls(
            evidence=evidence,
            kind=kind,
            label=label,
            value=value,
        )

        agent_catalog_entry.additional_properties = d
        return agent_catalog_entry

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
