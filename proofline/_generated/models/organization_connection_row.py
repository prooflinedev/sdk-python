from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_connection_group import OrganizationConnectionGroup
from ..models.organization_connection_state import OrganizationConnectionState
from ..types import UNSET, Unset

T = TypeVar("T", bound="OrganizationConnectionRow")


@_attrs_define
class OrganizationConnectionRow:
    """
    Attributes:
        group (OrganizationConnectionGroup):
        provider (str): Provider identifier, such as GITHUB, AWS or JIRA_CLOUD.
        state (OrganizationConnectionState):
        account_display_name (None | str | Unset): The provider's account name or identifier, when known.
        connection_id (None | Unset | UUID): Stable identifier for actions on this connection, when it has an individual
            target.
        installation_settings_url (None | str | Unset): The GitHub App installation settings for this organization.
        reason (None | str | Unset): Why the connection needs attention.
    """

    group: OrganizationConnectionGroup
    provider: str
    state: OrganizationConnectionState
    account_display_name: None | str | Unset = UNSET
    connection_id: None | Unset | UUID = UNSET
    installation_settings_url: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group = self.group.value

        provider = self.provider

        state = self.state.value

        account_display_name: None | str | Unset
        if isinstance(self.account_display_name, Unset):
            account_display_name = UNSET
        else:
            account_display_name = self.account_display_name

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        elif isinstance(self.connection_id, UUID):
            connection_id = str(self.connection_id)
        else:
            connection_id = self.connection_id

        installation_settings_url: None | str | Unset
        if isinstance(self.installation_settings_url, Unset):
            installation_settings_url = UNSET
        else:
            installation_settings_url = self.installation_settings_url

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "group": group,
                "provider": provider,
                "state": state,
            }
        )
        if account_display_name is not UNSET:
            field_dict["account_display_name"] = account_display_name
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if installation_settings_url is not UNSET:
            field_dict["installation_settings_url"] = installation_settings_url
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        group = OrganizationConnectionGroup(d.pop("group"))

        provider = d.pop("provider")

        state = OrganizationConnectionState(d.pop("state"))

        def _parse_account_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_display_name = _parse_account_display_name(d.pop("account_display_name", UNSET))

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

        def _parse_installation_settings_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        installation_settings_url = _parse_installation_settings_url(
            d.pop("installation_settings_url", UNSET)
        )

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        organization_connection_row = cls(
            group=group,
            provider=provider,
            state=state,
            account_display_name=account_display_name,
            connection_id=connection_id,
            installation_settings_url=installation_settings_url,
            reason=reason,
        )

        organization_connection_row.additional_properties = d
        return organization_connection_row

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
