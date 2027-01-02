from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.api_scope_type_0 import ApiScopeType0
from ..models.token_kind_type_0 import TokenKindType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApiTokenView")


@_attrs_define
class ApiTokenView:
    """
    Attributes:
        created_at (datetime.datetime):
        created_by_login (str):
        created_by_user_id (UUID):
        display_prefix (str):
        expires_at (datetime.datetime):
        id (UUID):
        kind (Literal['SERVICE_ACCOUNT'] | TokenKindType0):
        name (str):
        organization_id (UUID):
        scopes (list[ApiScopeType0 | Literal['agent_sessions:start'] | Literal['cloud:connect'] |
            Literal['coverage:write'] | Literal['investigations:request'] | Literal['knowledge:read'] |
            Literal['org:configure'] | Literal['org:read'] | Literal['plans:implement'] | Literal['recorder:ai'] |
            Literal['recorder:issues'] | Literal['recorder:read'] | Literal['recorder:reports'] | Literal['scans:request'] |
            Literal['setup:write'] | Literal['ui_preview:mint']]):
        created_by_name (None | str | Unset): The creator's GitHub profile name, when they set one. Display only.
        last_used_at (datetime.datetime | None | Unset):
        repository_ids (list[UUID] | None | Unset):
        revoked_at (datetime.datetime | None | Unset):
        revoked_by_user_id (None | Unset | UUID):
        user_id (None | Unset | UUID):
    """

    created_at: datetime.datetime
    created_by_login: str
    created_by_user_id: UUID
    display_prefix: str
    expires_at: datetime.datetime
    id: UUID
    kind: Literal["SERVICE_ACCOUNT"] | TokenKindType0
    name: str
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
    created_by_name: None | str | Unset = UNSET
    last_used_at: datetime.datetime | None | Unset = UNSET
    repository_ids: list[UUID] | None | Unset = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    revoked_by_user_id: None | Unset | UUID = UNSET
    user_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        created_by_login = self.created_by_login

        created_by_user_id = str(self.created_by_user_id)

        display_prefix = self.display_prefix

        expires_at = self.expires_at.isoformat()

        id = str(self.id)

        kind: Literal["SERVICE_ACCOUNT"] | str
        if isinstance(self.kind, TokenKindType0):
            kind = self.kind.value
        else:
            kind = self.kind

        name = self.name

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

        created_by_name: None | str | Unset
        if isinstance(self.created_by_name, Unset):
            created_by_name = UNSET
        else:
            created_by_name = self.created_by_name

        last_used_at: None | str | Unset
        if isinstance(self.last_used_at, Unset):
            last_used_at = UNSET
        elif isinstance(self.last_used_at, datetime.datetime):
            last_used_at = self.last_used_at.isoformat()
        else:
            last_used_at = self.last_used_at

        repository_ids: list[str] | None | Unset
        if isinstance(self.repository_ids, Unset):
            repository_ids = UNSET
        elif isinstance(self.repository_ids, list):
            repository_ids = []
            for repository_ids_type_0_item_data in self.repository_ids:
                repository_ids_type_0_item = str(repository_ids_type_0_item_data)
                repository_ids.append(repository_ids_type_0_item)

        else:
            repository_ids = self.repository_ids

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        revoked_by_user_id: None | str | Unset
        if isinstance(self.revoked_by_user_id, Unset):
            revoked_by_user_id = UNSET
        elif isinstance(self.revoked_by_user_id, UUID):
            revoked_by_user_id = str(self.revoked_by_user_id)
        else:
            revoked_by_user_id = self.revoked_by_user_id

        user_id: None | str | Unset
        if isinstance(self.user_id, Unset):
            user_id = UNSET
        elif isinstance(self.user_id, UUID):
            user_id = str(self.user_id)
        else:
            user_id = self.user_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "created_by_login": created_by_login,
                "created_by_user_id": created_by_user_id,
                "display_prefix": display_prefix,
                "expires_at": expires_at,
                "id": id,
                "kind": kind,
                "name": name,
                "organization_id": organization_id,
                "scopes": scopes,
            }
        )
        if created_by_name is not UNSET:
            field_dict["created_by_name"] = created_by_name
        if last_used_at is not UNSET:
            field_dict["last_used_at"] = last_used_at
        if repository_ids is not UNSET:
            field_dict["repository_ids"] = repository_ids
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if revoked_by_user_id is not UNSET:
            field_dict["revoked_by_user_id"] = revoked_by_user_id
        if user_id is not UNSET:
            field_dict["user_id"] = user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by_login = d.pop("created_by_login")

        created_by_user_id = UUID(d.pop("created_by_user_id"))

        display_prefix = d.pop("display_prefix")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = UUID(d.pop("id"))

        def _parse_kind(data: object) -> Literal["SERVICE_ACCOUNT"] | TokenKindType0:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_token_kind_type_0 = TokenKindType0(data)

                return componentsschemas_token_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SERVICE_ACCOUNT"):
                raise TypeError()
            componentsschemas_token_kind_type_1 = cast(Literal["SERVICE_ACCOUNT"], data)
            if componentsschemas_token_kind_type_1 != "SERVICE_ACCOUNT":
                raise ValueError(
                    f"/components/schemas/TokenKind_type_1 must match const 'SERVICE_ACCOUNT', got '{componentsschemas_token_kind_type_1}'"
                )
            return componentsschemas_token_kind_type_1

        kind = _parse_kind(d.pop("kind"))

        name = d.pop("name")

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

        def _parse_created_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_by_name = _parse_created_by_name(d.pop("created_by_name", UNSET))

        def _parse_last_used_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_used_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_used_at = _parse_last_used_at(d.pop("last_used_at", UNSET))

        def _parse_repository_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                repository_ids_type_0 = []
                _repository_ids_type_0 = data
                for repository_ids_type_0_item_data in _repository_ids_type_0:
                    repository_ids_type_0_item = UUID(repository_ids_type_0_item_data)

                    repository_ids_type_0.append(repository_ids_type_0_item)

                return repository_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        repository_ids = _parse_repository_ids(d.pop("repository_ids", UNSET))

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        def _parse_revoked_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_by_user_id_type_0 = UUID(data)

                return revoked_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        revoked_by_user_id = _parse_revoked_by_user_id(d.pop("revoked_by_user_id", UNSET))

        def _parse_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                user_id_type_0 = UUID(data)

                return user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        user_id = _parse_user_id(d.pop("user_id", UNSET))

        api_token_view = cls(
            created_at=created_at,
            created_by_login=created_by_login,
            created_by_user_id=created_by_user_id,
            display_prefix=display_prefix,
            expires_at=expires_at,
            id=id,
            kind=kind,
            name=name,
            organization_id=organization_id,
            scopes=scopes,
            created_by_name=created_by_name,
            last_used_at=last_used_at,
            repository_ids=repository_ids,
            revoked_at=revoked_at,
            revoked_by_user_id=revoked_by_user_id,
            user_id=user_id,
        )

        api_token_view.additional_properties = d
        return api_token_view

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
