from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_scope_type_0 import ApiScopeType0
from ..types import UNSET, Unset

T = TypeVar("T", bound="NewServiceKey")


@_attrs_define
class NewServiceKey:
    """
    Attributes:
        name (str):
        scopes (list[ApiScopeType0 | Literal['agent_sessions:start'] | Literal['cloud:connect'] |
            Literal['coverage:write'] | Literal['investigations:request'] | Literal['knowledge:read'] |
            Literal['org:configure'] | Literal['org:read'] | Literal['plans:implement'] | Literal['recorder:ai'] |
            Literal['recorder:issues'] | Literal['recorder:read'] | Literal['recorder:reports'] | Literal['scans:request'] |
            Literal['setup:write'] | Literal['ui_preview:mint']]):
        expires_in_days (int | None | Unset):
        repository_ids (list[UUID] | None | Unset): Narrows the account's grants for this key; it never adds a
            repository.
    """

    name: str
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
    expires_in_days: int | None | Unset = UNSET
    repository_ids: list[UUID] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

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

        expires_in_days: int | None | Unset
        if isinstance(self.expires_in_days, Unset):
            expires_in_days = UNSET
        else:
            expires_in_days = self.expires_in_days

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

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "scopes": scopes,
            }
        )
        if expires_in_days is not UNSET:
            field_dict["expires_in_days"] = expires_in_days
        if repository_ids is not UNSET:
            field_dict["repository_ids"] = repository_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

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

        def _parse_expires_in_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        expires_in_days = _parse_expires_in_days(d.pop("expires_in_days", UNSET))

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

        new_service_key = cls(
            name=name,
            scopes=scopes,
            expires_in_days=expires_in_days,
            repository_ids=repository_ids,
        )

        return new_service_key
