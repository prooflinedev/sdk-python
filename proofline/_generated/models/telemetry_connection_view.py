from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.telemetry_connection_status import TelemetryConnectionStatus
from ..models.telemetry_provider import TelemetryProvider
from ..models.telemetry_region import TelemetryRegion
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sentry_alert_refusal import SentryAlertRefusal


T = TypeVar("T", bound="TelemetryConnectionView")


@_attrs_define
class TelemetryConnectionView:
    """
    Attributes:
        created_at (datetime.datetime):
        created_by (UUID): The administrator who made the connection.
        environment_ids (list[UUID]): The environments whose telemetry this connection may serve.
        id (UUID): The connection's ID.
        organization_slug (str): The organization slug reads address.
        provider (TelemetryProvider):
        provider_organization_id (str): The provider's stable organization ID, which verification proved.
        region (TelemetryRegion): Sentry's SaaS data regions, `kian_sentry::telemetry::Region` by another
             spelling. Self-hosted Sentry is out of scope.
        status (TelemetryConnectionStatus):
        disconnected_at (datetime.datetime | None | Unset):
        last_alert_refusal (None | SentryAlertRefusal | Unset): The newest Sentry alert this connection refused, of any
            cause.
        last_link_refusal (None | SentryAlertRefusal | Unset): The newest Sentry issue alert this connection refused
            because it
             served no environment or several. An issue alert opens an
             investigation only through a connection linked to exactly one
             environment; a metric alert refused later does not replace it.
        link_refusal_since (datetime.datetime | None | Unset): The first issue alert refused after a recorded repair of
            the links.
             Older refusals without a known repair have no occurrence start.
    """

    created_at: datetime.datetime
    created_by: UUID
    environment_ids: list[UUID]
    id: UUID
    organization_slug: str
    provider: TelemetryProvider
    provider_organization_id: str
    region: TelemetryRegion
    status: TelemetryConnectionStatus
    disconnected_at: datetime.datetime | None | Unset = UNSET
    last_alert_refusal: None | SentryAlertRefusal | Unset = UNSET
    last_link_refusal: None | SentryAlertRefusal | Unset = UNSET
    link_refusal_since: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sentry_alert_refusal import SentryAlertRefusal  # noqa: PLC0415

        created_at = self.created_at.isoformat()

        created_by = str(self.created_by)

        environment_ids = []
        for environment_ids_item_data in self.environment_ids:
            environment_ids_item = str(environment_ids_item_data)
            environment_ids.append(environment_ids_item)

        id = str(self.id)

        organization_slug = self.organization_slug

        provider = self.provider.value

        provider_organization_id = self.provider_organization_id

        region = self.region.value

        status = self.status.value

        disconnected_at: None | str | Unset
        if isinstance(self.disconnected_at, Unset):
            disconnected_at = UNSET
        elif isinstance(self.disconnected_at, datetime.datetime):
            disconnected_at = self.disconnected_at.isoformat()
        else:
            disconnected_at = self.disconnected_at

        last_alert_refusal: dict[str, Any] | None | Unset
        if isinstance(self.last_alert_refusal, Unset):
            last_alert_refusal = UNSET
        elif isinstance(self.last_alert_refusal, SentryAlertRefusal):
            last_alert_refusal = self.last_alert_refusal.to_dict()
        else:
            last_alert_refusal = self.last_alert_refusal

        last_link_refusal: dict[str, Any] | None | Unset
        if isinstance(self.last_link_refusal, Unset):
            last_link_refusal = UNSET
        elif isinstance(self.last_link_refusal, SentryAlertRefusal):
            last_link_refusal = self.last_link_refusal.to_dict()
        else:
            last_link_refusal = self.last_link_refusal

        link_refusal_since: None | str | Unset
        if isinstance(self.link_refusal_since, Unset):
            link_refusal_since = UNSET
        elif isinstance(self.link_refusal_since, datetime.datetime):
            link_refusal_since = self.link_refusal_since.isoformat()
        else:
            link_refusal_since = self.link_refusal_since

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "created_by": created_by,
                "environment_ids": environment_ids,
                "id": id,
                "organization_slug": organization_slug,
                "provider": provider,
                "provider_organization_id": provider_organization_id,
                "region": region,
                "status": status,
            }
        )
        if disconnected_at is not UNSET:
            field_dict["disconnected_at"] = disconnected_at
        if last_alert_refusal is not UNSET:
            field_dict["last_alert_refusal"] = last_alert_refusal
        if last_link_refusal is not UNSET:
            field_dict["last_link_refusal"] = last_link_refusal
        if link_refusal_since is not UNSET:
            field_dict["link_refusal_since"] = link_refusal_since

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sentry_alert_refusal import SentryAlertRefusal  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by = UUID(d.pop("created_by"))

        environment_ids = []
        _environment_ids = d.pop("environment_ids")
        for environment_ids_item_data in _environment_ids:
            environment_ids_item = UUID(environment_ids_item_data)

            environment_ids.append(environment_ids_item)

        id = UUID(d.pop("id"))

        organization_slug = d.pop("organization_slug")

        provider = TelemetryProvider(d.pop("provider"))

        provider_organization_id = d.pop("provider_organization_id")

        region = TelemetryRegion(d.pop("region"))

        status = TelemetryConnectionStatus(d.pop("status"))

        def _parse_disconnected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                disconnected_at_type_0 = datetime.datetime.fromisoformat(data)

                return disconnected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        disconnected_at = _parse_disconnected_at(d.pop("disconnected_at", UNSET))

        def _parse_last_alert_refusal(data: object) -> None | SentryAlertRefusal | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_alert_refusal_type_0 = SentryAlertRefusal.from_dict(data)

                return last_alert_refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SentryAlertRefusal | Unset, data)

        last_alert_refusal = _parse_last_alert_refusal(d.pop("last_alert_refusal", UNSET))

        def _parse_last_link_refusal(data: object) -> None | SentryAlertRefusal | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_link_refusal_type_0 = SentryAlertRefusal.from_dict(data)

                return last_link_refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SentryAlertRefusal | Unset, data)

        last_link_refusal = _parse_last_link_refusal(d.pop("last_link_refusal", UNSET))

        def _parse_link_refusal_since(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                link_refusal_since_type_0 = datetime.datetime.fromisoformat(data)

                return link_refusal_since_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        link_refusal_since = _parse_link_refusal_since(d.pop("link_refusal_since", UNSET))

        telemetry_connection_view = cls(
            created_at=created_at,
            created_by=created_by,
            environment_ids=environment_ids,
            id=id,
            organization_slug=organization_slug,
            provider=provider,
            provider_organization_id=provider_organization_id,
            region=region,
            status=status,
            disconnected_at=disconnected_at,
            last_alert_refusal=last_alert_refusal,
            last_link_refusal=last_link_refusal,
            link_refusal_since=link_refusal_since,
        )

        telemetry_connection_view.additional_properties = d
        return telemetry_connection_view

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
