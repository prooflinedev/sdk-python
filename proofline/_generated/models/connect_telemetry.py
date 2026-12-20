from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.telemetry_provider import TelemetryProvider
from ..models.telemetry_region import TelemetryRegion

T = TypeVar("T", bound="ConnectTelemetry")


@_attrs_define
class ConnectTelemetry:
    """
    Attributes:
        auth_token (str): The internal integration's token, holding exactly `org:read`,
             `project:read` and `event:read`. Kept only in the connector vault.
        client_secret (str): The internal integration's client secret, which signs its webhooks.
             Kept only in the connector vault.
        organization_slug (str): The Sentry organization slug: lowercase letters, digits, `-` and `_`.
        provider (TelemetryProvider):
        region (TelemetryRegion): Sentry's SaaS data regions, `kian_sentry::telemetry::Region` by another
             spelling. Self-hosted Sentry is out of scope.
    """

    auth_token: str
    client_secret: str
    organization_slug: str
    provider: TelemetryProvider
    region: TelemetryRegion

    def to_dict(self) -> dict[str, Any]:
        auth_token = self.auth_token

        client_secret = self.client_secret

        organization_slug = self.organization_slug

        provider = self.provider.value

        region = self.region.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "auth_token": auth_token,
                "client_secret": client_secret,
                "organization_slug": organization_slug,
                "provider": provider,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auth_token = d.pop("auth_token")

        client_secret = d.pop("client_secret")

        organization_slug = d.pop("organization_slug")

        provider = TelemetryProvider(d.pop("provider"))

        region = TelemetryRegion(d.pop("region"))

        connect_telemetry = cls(
            auth_token=auth_token,
            client_secret=client_secret,
            organization_slug=organization_slug,
            provider=provider,
            region=region,
        )

        return connect_telemetry
