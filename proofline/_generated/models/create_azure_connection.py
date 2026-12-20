from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAzureConnection")


@_attrs_define
class CreateAzureConnection:
    """
    Attributes:
        entra_tenant_id (UUID):
        environment_id (UUID):
        managed_identity_client_id (UUID):
        managed_identity_resource_id (str):
        subscription_id (UUID):
        subscription_name (None | str | Unset):
    """

    entra_tenant_id: UUID
    environment_id: UUID
    managed_identity_client_id: UUID
    managed_identity_resource_id: str
    subscription_id: UUID
    subscription_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entra_tenant_id = str(self.entra_tenant_id)

        environment_id = str(self.environment_id)

        managed_identity_client_id = str(self.managed_identity_client_id)

        managed_identity_resource_id = self.managed_identity_resource_id

        subscription_id = str(self.subscription_id)

        subscription_name: None | str | Unset
        if isinstance(self.subscription_name, Unset):
            subscription_name = UNSET
        else:
            subscription_name = self.subscription_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entra_tenant_id": entra_tenant_id,
                "environment_id": environment_id,
                "managed_identity_client_id": managed_identity_client_id,
                "managed_identity_resource_id": managed_identity_resource_id,
                "subscription_id": subscription_id,
            }
        )
        if subscription_name is not UNSET:
            field_dict["subscription_name"] = subscription_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        entra_tenant_id = UUID(d.pop("entra_tenant_id"))

        environment_id = UUID(d.pop("environment_id"))

        managed_identity_client_id = UUID(d.pop("managed_identity_client_id"))

        managed_identity_resource_id = d.pop("managed_identity_resource_id")

        subscription_id = UUID(d.pop("subscription_id"))

        def _parse_subscription_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subscription_name = _parse_subscription_name(d.pop("subscription_name", UNSET))

        create_azure_connection = cls(
            entra_tenant_id=entra_tenant_id,
            environment_id=environment_id,
            managed_identity_client_id=managed_identity_client_id,
            managed_identity_resource_id=managed_identity_resource_id,
            subscription_id=subscription_id,
            subscription_name=subscription_name,
        )

        return create_azure_connection
