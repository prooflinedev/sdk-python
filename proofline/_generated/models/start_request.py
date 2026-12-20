from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="StartRequest")


@_attrs_define
class StartRequest:
    """
    Attributes:
        provider (str): `JIRA_CLOUD`, `CONFLUENCE_CLOUD`, `LINEAR`, `ASANA`, `NOTION` or
             `GOOGLE_DRIVE`.
        resource_ids (list[str]): Stable provider IDs of the projects, spaces or teams reviews may read.
             For Notion, the UUIDs of the root pages and databases; for Google
             Drive, the IDs of the folders.
        account_id (None | str | Unset): The stable account to bind, when the administrator chose one. For
             Notion, the workspace ID; for Google Drive, the consenting user's
             Drive permission ID.
        connection_id (None | Unset | UUID): The connection to authorize again; absent for a new one.
    """

    provider: str
    resource_ids: list[str]
    account_id: None | str | Unset = UNSET
    connection_id: None | Unset | UUID = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        resource_ids = self.resource_ids

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        elif isinstance(self.connection_id, UUID):
            connection_id = str(self.connection_id)
        else:
            connection_id = self.connection_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "resource_ids": resource_ids,
            }
        )
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        resource_ids = cast(list[str], d.pop("resource_ids"))

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("account_id", UNSET))

        def _parse_connection_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                connection_id_type_0 = UUID(data)

                return connection_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        connection_id = _parse_connection_id(d.pop("connection_id", UNSET))

        start_request = cls(
            provider=provider,
            resource_ids=resource_ids,
            account_id=account_id,
            connection_id=connection_id,
        )

        return start_request
