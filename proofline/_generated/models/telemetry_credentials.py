from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TelemetryCredentials")


@_attrs_define
class TelemetryCredentials:
    """
    Attributes:
        auth_token (str): The internal integration's token, holding exactly `org:read`,
             `project:read` and `event:read`. Kept only in the connector vault.
        client_secret (str): The internal integration's client secret, which signs its webhooks.
             Kept only in the connector vault.
    """

    auth_token: str
    client_secret: str

    def to_dict(self) -> dict[str, Any]:
        auth_token = self.auth_token

        client_secret = self.client_secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "auth_token": auth_token,
                "client_secret": client_secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        auth_token = d.pop("auth_token")

        client_secret = d.pop("client_secret")

        telemetry_credentials = cls(
            auth_token=auth_token,
            client_secret=client_secret,
        )

        return telemetry_credentials
