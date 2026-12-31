from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.organization_connection_group import OrganizationConnectionGroup
from ..models.organization_connection_state import OrganizationConnectionState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_diagnosis import SetupDiagnosis


T = TypeVar("T", bound="OrganizationConnectionRow")


@_attrs_define
class OrganizationConnectionRow:
    """
    Attributes:
        group (OrganizationConnectionGroup):
        provider (str): Provider identifier, such as GITHUB, AWS or JIRA_CLOUD.
        state (OrganizationConnectionState):
        account_display_name (None | str | Unset): The provider's human-readable account or workspace name, when known.
        connection_id (None | Unset | UUID): Stable identifier for actions on this connection, when it has an individual
            target.
        installation_settings_url (None | str | Unset): The GitHub App installation settings for this organization.
        reason (None | str | Unset): Why the connection needs attention.
        account_id (None | str | Unset): The provider's secondary account or workspace identifier, when distinct from
            the display name.
        service_display_name (None | str | Unset): The service or resource kind this connection reads, when a provider
            has multiple kinds.
        revision (None | str | Unset): Display-name revision to quote in If-Match when editing an AWS connection.
        setup_revision (None | str | Unset): Quote in If-Match to change the AWS role setup or discard a handshake.
        diagnosis (None | SetupDiagnosis | Unset): Structured reason, sentence, fix, actor and retry timing when this
             connection needs attention.
    """

    group: OrganizationConnectionGroup
    provider: str
    state: OrganizationConnectionState
    account_display_name: None | str | Unset = UNSET
    connection_id: None | Unset | UUID = UNSET
    installation_settings_url: None | str | Unset = UNSET
    reason: None | str | Unset = UNSET
    account_id: None | str | Unset = UNSET
    service_display_name: None | str | Unset = UNSET
    revision: None | str | Unset = UNSET
    setup_revision: None | str | Unset = UNSET
    diagnosis: None | SetupDiagnosis | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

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

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        service_display_name: None | str | Unset
        if isinstance(self.service_display_name, Unset):
            service_display_name = UNSET
        else:
            service_display_name = self.service_display_name

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        setup_revision: None | str | Unset
        if isinstance(self.setup_revision, Unset):
            setup_revision = UNSET
        else:
            setup_revision = self.setup_revision

        diagnosis: dict[str, Any] | None | Unset
        if isinstance(self.diagnosis, Unset):
            diagnosis = UNSET
        elif isinstance(self.diagnosis, SetupDiagnosis):
            diagnosis = self.diagnosis.to_dict()
        else:
            diagnosis = self.diagnosis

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
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if service_display_name is not UNSET:
            field_dict["service_display_name"] = service_display_name
        if revision is not UNSET:
            field_dict["revision"] = revision
        if setup_revision is not UNSET:
            field_dict["setup_revision"] = setup_revision
        if diagnosis is not UNSET:
            field_dict["diagnosis"] = diagnosis

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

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

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("account_id", UNSET))

        def _parse_service_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_display_name = _parse_service_display_name(d.pop("service_display_name", UNSET))

        def _parse_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_setup_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        setup_revision = _parse_setup_revision(d.pop("setup_revision", UNSET))

        def _parse_diagnosis(data: object) -> None | SetupDiagnosis | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                diagnosis_type_0 = SetupDiagnosis.from_dict(data)

                return diagnosis_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupDiagnosis | Unset, data)

        diagnosis = _parse_diagnosis(d.pop("diagnosis", UNSET))

        organization_connection_row = cls(
            group=group,
            provider=provider,
            state=state,
            account_display_name=account_display_name,
            connection_id=connection_id,
            installation_settings_url=installation_settings_url,
            reason=reason,
            account_id=account_id,
            service_display_name=service_display_name,
            revision=revision,
            setup_revision=setup_revision,
            diagnosis=diagnosis,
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
