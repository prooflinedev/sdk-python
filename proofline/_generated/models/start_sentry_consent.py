from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.telemetry_region import TelemetryRegion

T = TypeVar("T", bound="StartSentryConsent")


@_attrs_define
class StartSentryConsent:
    """The Sentry organization an administrator asks to connect by signing in.

    Attributes:
        organization_slug (str):
        region (TelemetryRegion): Sentry's SaaS data regions, `kian_sentry::telemetry::Region` by another
             spelling. Self-hosted Sentry is out of scope.
    """

    organization_slug: str
    region: TelemetryRegion

    def to_dict(self) -> dict[str, Any]:
        organization_slug = self.organization_slug

        region = self.region.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "organization_slug": organization_slug,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        organization_slug = d.pop("organization_slug")

        region = TelemetryRegion(d.pop("region"))

        start_sentry_consent = cls(
            organization_slug=organization_slug,
            region=region,
        )

        return start_sentry_consent
