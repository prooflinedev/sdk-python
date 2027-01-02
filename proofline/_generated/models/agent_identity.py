from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentIdentity")


@_attrs_define
class AgentIdentity:
    """
    Attributes:
        active (bool):
        created_at (datetime.datetime):
        kind (Literal['GITHUB_ACCOUNT'] | Literal['GITHUB_APP'] | Literal['GITLAB_USER'] | Literal['TRAILER_ADDRESS']):
            How an agent identity is recognized. Logins and names never are.
        label (str):
        revision (int):
        value (str): A GitHub user or App id, a GitLab user id, or a lowercased trailer
             address.
        login (None | str | Unset): A GitHub account's login, from a bot pull request it opened in this
             organization. Display only; a login is never matched.
        provider_host (None | str | Unset): The GitLab host a GitLab user id belongs to, recorded from the
             organization's source when it was declared. Absent for other kinds.
    """

    active: bool
    created_at: datetime.datetime
    kind: (
        Literal["GITHUB_ACCOUNT"]
        | Literal["GITHUB_APP"]
        | Literal["GITLAB_USER"]
        | Literal["TRAILER_ADDRESS"]
    )
    label: str
    revision: int
    value: str
    login: None | str | Unset = UNSET
    provider_host: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        created_at = self.created_at.isoformat()

        kind: (
            Literal["GITHUB_ACCOUNT"]
            | Literal["GITHUB_APP"]
            | Literal["GITLAB_USER"]
            | Literal["TRAILER_ADDRESS"]
        )
        kind = self.kind

        label = self.label

        revision = self.revision

        value = self.value

        login: None | str | Unset
        if isinstance(self.login, Unset):
            login = UNSET
        else:
            login = self.login

        provider_host: None | str | Unset
        if isinstance(self.provider_host, Unset):
            provider_host = UNSET
        else:
            provider_host = self.provider_host

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "active": active,
                "created_at": created_at,
                "kind": kind,
                "label": label,
                "revision": revision,
                "value": value,
            }
        )
        if login is not UNSET:
            field_dict["login"] = login
        if provider_host is not UNSET:
            field_dict["provider_host"] = provider_host

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        active = d.pop("active")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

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

        revision = d.pop("revision")

        value = d.pop("value")

        def _parse_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        login = _parse_login(d.pop("login", UNSET))

        def _parse_provider_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_host = _parse_provider_host(d.pop("provider_host", UNSET))

        agent_identity = cls(
            active=active,
            created_at=created_at,
            kind=kind,
            label=label,
            revision=revision,
            value=value,
            login=login,
            provider_host=provider_host,
        )

        agent_identity.additional_properties = d
        return agent_identity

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
