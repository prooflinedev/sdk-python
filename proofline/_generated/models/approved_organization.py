from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.api_scope_type_0 import ApiScopeType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.organization_delegation import OrganizationDelegation
    from ..models.organization_source import OrganizationSource


T = TypeVar("T", bound="ApprovedOrganization")


@_attrs_define
class ApprovedOrganization:
    """
    Attributes:
        github_login (str):
        organization_id (UUID):
        scopes (list[ApiScopeType0 | Literal['agent_sessions:start'] | Literal['cloud:connect'] |
            Literal['coverage:write'] | Literal['investigations:request'] | Literal['knowledge:read'] |
            Literal['org:configure'] | Literal['org:read'] | Literal['plans:implement'] | Literal['recorder:ai'] |
            Literal['recorder:issues'] | Literal['recorder:read'] | Literal['recorder:reports'] | Literal['scans:request'] |
            Literal['setup:write'] | Literal['ui_preview:mint']]):
        delegation (None | OrganizationDelegation | Unset):
        source (None | OrganizationSource | Unset):
    """

    github_login: str
    organization_id: UUID
    scopes: list[
        ApiScopeType0
        | Literal["agent_sessions:start"]
        | Literal["cloud:connect"]
        | Literal["coverage:write"]
        | Literal["investigations:request"]
        | Literal["knowledge:read"]
        | Literal["org:configure"]
        | Literal["org:read"]
        | Literal["plans:implement"]
        | Literal["recorder:ai"]
        | Literal["recorder:issues"]
        | Literal["recorder:read"]
        | Literal["recorder:reports"]
        | Literal["scans:request"]
        | Literal["setup:write"]
        | Literal["ui_preview:mint"]
    ]
    delegation: None | OrganizationDelegation | Unset = UNSET
    source: None | OrganizationSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.organization_delegation import OrganizationDelegation  # noqa: PLC0415
        from ..models.organization_source import OrganizationSource  # noqa: PLC0415

        github_login = self.github_login

        organization_id = str(self.organization_id)

        scopes = []
        for scopes_item_data in self.scopes:
            scopes_item: (
                Literal["agent_sessions:start"]
                | Literal["cloud:connect"]
                | Literal["coverage:write"]
                | Literal["investigations:request"]
                | Literal["knowledge:read"]
                | Literal["org:configure"]
                | Literal["org:read"]
                | Literal["plans:implement"]
                | Literal["recorder:ai"]
                | Literal["recorder:issues"]
                | Literal["recorder:read"]
                | Literal["recorder:reports"]
                | Literal["scans:request"]
                | Literal["setup:write"]
                | Literal["ui_preview:mint"]
                | str
            )
            if isinstance(scopes_item_data, ApiScopeType0):
                scopes_item = scopes_item_data.value
            else:
                scopes_item = scopes_item_data
            scopes.append(scopes_item)

        delegation: dict[str, Any] | None | Unset
        if isinstance(self.delegation, Unset):
            delegation = UNSET
        elif isinstance(self.delegation, OrganizationDelegation):
            delegation = self.delegation.to_dict()
        else:
            delegation = self.delegation

        source: dict[str, Any] | None | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        elif isinstance(self.source, OrganizationSource):
            source = self.source.to_dict()
        else:
            source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "github_login": github_login,
                "organization_id": organization_id,
                "scopes": scopes,
            }
        )
        if delegation is not UNSET:
            field_dict["delegation"] = delegation
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.organization_delegation import OrganizationDelegation  # noqa: PLC0415
        from ..models.organization_source import OrganizationSource  # noqa: PLC0415

        d = dict(src_dict)
        github_login = d.pop("github_login")

        organization_id = UUID(d.pop("organization_id"))

        scopes = []
        _scopes = d.pop("scopes")
        for scopes_item_data in _scopes:

            def _parse_scopes_item(
                data: object,
            ) -> (
                ApiScopeType0
                | Literal["agent_sessions:start"]
                | Literal["cloud:connect"]
                | Literal["coverage:write"]
                | Literal["investigations:request"]
                | Literal["knowledge:read"]
                | Literal["org:configure"]
                | Literal["org:read"]
                | Literal["plans:implement"]
                | Literal["recorder:ai"]
                | Literal["recorder:issues"]
                | Literal["recorder:read"]
                | Literal["recorder:reports"]
                | Literal["scans:request"]
                | Literal["setup:write"]
                | Literal["ui_preview:mint"]
            ):
                try:
                    if not isinstance(data, str):
                        raise TypeError()
                    componentsschemas_api_scope_type_0 = ApiScopeType0(data)

                    return componentsschemas_api_scope_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "knowledge:read"):
                        raise TypeError()
                    componentsschemas_api_scope_type_1 = cast(Literal["knowledge:read"], data)
                    if componentsschemas_api_scope_type_1 != "knowledge:read":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_1 must match const 'knowledge:read', got '{componentsschemas_api_scope_type_1}'"
                        )
                    return componentsschemas_api_scope_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "agent_sessions:start"):
                        raise TypeError()
                    componentsschemas_api_scope_type_2 = cast(Literal["agent_sessions:start"], data)
                    if componentsschemas_api_scope_type_2 != "agent_sessions:start":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_2 must match const 'agent_sessions:start', got '{componentsschemas_api_scope_type_2}'"
                        )
                    return componentsschemas_api_scope_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "plans:implement"):
                        raise TypeError()
                    componentsschemas_api_scope_type_3 = cast(Literal["plans:implement"], data)
                    if componentsschemas_api_scope_type_3 != "plans:implement":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_3 must match const 'plans:implement', got '{componentsschemas_api_scope_type_3}'"
                        )
                    return componentsschemas_api_scope_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "recorder:read"):
                        raise TypeError()
                    componentsschemas_api_scope_type_4 = cast(Literal["recorder:read"], data)
                    if componentsschemas_api_scope_type_4 != "recorder:read":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_4 must match const 'recorder:read', got '{componentsschemas_api_scope_type_4}'"
                        )
                    return componentsschemas_api_scope_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "recorder:ai"):
                        raise TypeError()
                    componentsschemas_api_scope_type_5 = cast(Literal["recorder:ai"], data)
                    if componentsschemas_api_scope_type_5 != "recorder:ai":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_5 must match const 'recorder:ai', got '{componentsschemas_api_scope_type_5}'"
                        )
                    return componentsschemas_api_scope_type_5
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "recorder:reports"):
                        raise TypeError()
                    componentsschemas_api_scope_type_6 = cast(Literal["recorder:reports"], data)
                    if componentsschemas_api_scope_type_6 != "recorder:reports":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_6 must match const 'recorder:reports', got '{componentsschemas_api_scope_type_6}'"
                        )
                    return componentsschemas_api_scope_type_6
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "recorder:issues"):
                        raise TypeError()
                    componentsschemas_api_scope_type_7 = cast(Literal["recorder:issues"], data)
                    if componentsschemas_api_scope_type_7 != "recorder:issues":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_7 must match const 'recorder:issues', got '{componentsschemas_api_scope_type_7}'"
                        )
                    return componentsschemas_api_scope_type_7
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "coverage:write"):
                        raise TypeError()
                    componentsschemas_api_scope_type_8 = cast(Literal["coverage:write"], data)
                    if componentsschemas_api_scope_type_8 != "coverage:write":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_8 must match const 'coverage:write', got '{componentsschemas_api_scope_type_8}'"
                        )
                    return componentsschemas_api_scope_type_8
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "setup:write"):
                        raise TypeError()
                    componentsschemas_api_scope_type_9 = cast(Literal["setup:write"], data)
                    if componentsschemas_api_scope_type_9 != "setup:write":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_9 must match const 'setup:write', got '{componentsschemas_api_scope_type_9}'"
                        )
                    return componentsschemas_api_scope_type_9
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "cloud:connect"):
                        raise TypeError()
                    componentsschemas_api_scope_type_10 = cast(Literal["cloud:connect"], data)
                    if componentsschemas_api_scope_type_10 != "cloud:connect":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_10 must match const 'cloud:connect', got '{componentsschemas_api_scope_type_10}'"
                        )
                    return componentsschemas_api_scope_type_10
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "scans:request"):
                        raise TypeError()
                    componentsschemas_api_scope_type_11 = cast(Literal["scans:request"], data)
                    if componentsschemas_api_scope_type_11 != "scans:request":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_11 must match const 'scans:request', got '{componentsschemas_api_scope_type_11}'"
                        )
                    return componentsschemas_api_scope_type_11
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "org:configure"):
                        raise TypeError()
                    componentsschemas_api_scope_type_12 = cast(Literal["org:configure"], data)
                    if componentsschemas_api_scope_type_12 != "org:configure":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_12 must match const 'org:configure', got '{componentsschemas_api_scope_type_12}'"
                        )
                    return componentsschemas_api_scope_type_12
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "org:read"):
                        raise TypeError()
                    componentsschemas_api_scope_type_13 = cast(Literal["org:read"], data)
                    if componentsschemas_api_scope_type_13 != "org:read":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_13 must match const 'org:read', got '{componentsschemas_api_scope_type_13}'"
                        )
                    return componentsschemas_api_scope_type_13
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not (type(data) is str and data == "ui_preview:mint"):
                        raise TypeError()
                    componentsschemas_api_scope_type_14 = cast(Literal["ui_preview:mint"], data)
                    if componentsschemas_api_scope_type_14 != "ui_preview:mint":
                        raise ValueError(
                            f"/components/schemas/ApiScope_type_14 must match const 'ui_preview:mint', got '{componentsschemas_api_scope_type_14}'"
                        )
                    return componentsschemas_api_scope_type_14
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not (type(data) is str and data == "investigations:request"):
                    raise TypeError()
                componentsschemas_api_scope_type_15 = cast(Literal["investigations:request"], data)
                if componentsschemas_api_scope_type_15 != "investigations:request":
                    raise ValueError(
                        f"/components/schemas/ApiScope_type_15 must match const 'investigations:request', got '{componentsschemas_api_scope_type_15}'"
                    )
                return componentsschemas_api_scope_type_15

            scopes_item = _parse_scopes_item(scopes_item_data)

            scopes.append(scopes_item)

        def _parse_delegation(data: object) -> None | OrganizationDelegation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                delegation_type_0 = OrganizationDelegation.from_dict(data)

                return delegation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationDelegation | Unset, data)

        delegation = _parse_delegation(d.pop("delegation", UNSET))

        def _parse_source(data: object) -> None | OrganizationSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                source_type_0 = OrganizationSource.from_dict(data)

                return source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OrganizationSource | Unset, data)

        source = _parse_source(d.pop("source", UNSET))

        approved_organization = cls(
            github_login=github_login,
            organization_id=organization_id,
            scopes=scopes,
            delegation=delegation,
            source=source,
        )

        approved_organization.additional_properties = d
        return approved_organization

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
