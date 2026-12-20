from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.slack_installation_status import SlackInstallationStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SlackInstallation")


@_attrs_define
class SlackInstallation:
    """
    Attributes:
        app_id (str):
        app_kind (str):
        created_by (UUID):
        expires_at (datetime.datetime):
        id (UUID):
        organization_id (UUID):
        status (SlackInstallationStatus):
        channel_id (None | str | Unset):
        status_detail (None | str | Unset):
        team_id (None | str | Unset):
        team_name (None | str | Unset):
    """

    app_id: str
    app_kind: str
    created_by: UUID
    expires_at: datetime.datetime
    id: UUID
    organization_id: UUID
    status: SlackInstallationStatus
    channel_id: None | str | Unset = UNSET
    status_detail: None | str | Unset = UNSET
    team_id: None | str | Unset = UNSET
    team_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        app_kind = self.app_kind

        created_by = str(self.created_by)

        expires_at = self.expires_at.isoformat()

        id = str(self.id)

        organization_id = str(self.organization_id)

        status = self.status.value

        channel_id: None | str | Unset
        if isinstance(self.channel_id, Unset):
            channel_id = UNSET
        else:
            channel_id = self.channel_id

        status_detail: None | str | Unset
        if isinstance(self.status_detail, Unset):
            status_detail = UNSET
        else:
            status_detail = self.status_detail

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        team_name: None | str | Unset
        if isinstance(self.team_name, Unset):
            team_name = UNSET
        else:
            team_name = self.team_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_id": app_id,
                "app_kind": app_kind,
                "created_by": created_by,
                "expires_at": expires_at,
                "id": id,
                "organization_id": organization_id,
                "status": status,
            }
        )
        if channel_id is not UNSET:
            field_dict["channel_id"] = channel_id
        if status_detail is not UNSET:
            field_dict["status_detail"] = status_detail
        if team_id is not UNSET:
            field_dict["team_id"] = team_id
        if team_name is not UNSET:
            field_dict["team_name"] = team_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("app_id")

        app_kind = d.pop("app_kind")

        created_by = UUID(d.pop("created_by"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        id = UUID(d.pop("id"))

        organization_id = UUID(d.pop("organization_id"))

        status = SlackInstallationStatus(d.pop("status"))

        def _parse_channel_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_id = _parse_channel_id(d.pop("channel_id", UNSET))

        def _parse_status_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_detail = _parse_status_detail(d.pop("status_detail", UNSET))

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("team_id", UNSET))

        def _parse_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_name = _parse_team_name(d.pop("team_name", UNSET))

        slack_installation = cls(
            app_id=app_id,
            app_kind=app_kind,
            created_by=created_by,
            expires_at=expires_at,
            id=id,
            organization_id=organization_id,
            status=status,
            channel_id=channel_id,
            status_detail=status_detail,
            team_id=team_id,
            team_name=team_name,
        )

        slack_installation.additional_properties = d
        return slack_installation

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
