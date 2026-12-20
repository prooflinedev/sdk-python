from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.azure_verify_state import AzureVerifyState
from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureConnection")


@_attrs_define
class AzureConnection:
    """
    Attributes:
        entra_tenant_id (UUID):
        environment_id (UUID):
        id (UUID):
        managed_identity_client_id (UUID):
        managed_identity_resource_id (str):
        permission_manifest_version (str):
        subscription_id (UUID):
        verify_state (AzureVerifyState):
        revoked_at (datetime.datetime | None | Unset):
        subscription_name (None | str | Unset):
        verified_at (datetime.datetime | None | Unset):
        verify_detail (None | str | Unset):
    """

    entra_tenant_id: UUID
    environment_id: UUID
    id: UUID
    managed_identity_client_id: UUID
    managed_identity_resource_id: str
    permission_manifest_version: str
    subscription_id: UUID
    verify_state: AzureVerifyState
    revoked_at: datetime.datetime | None | Unset = UNSET
    subscription_name: None | str | Unset = UNSET
    verified_at: datetime.datetime | None | Unset = UNSET
    verify_detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entra_tenant_id = str(self.entra_tenant_id)

        environment_id = str(self.environment_id)

        id = str(self.id)

        managed_identity_client_id = str(self.managed_identity_client_id)

        managed_identity_resource_id = self.managed_identity_resource_id

        permission_manifest_version = self.permission_manifest_version

        subscription_id = str(self.subscription_id)

        verify_state = self.verify_state.value

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        subscription_name: None | str | Unset
        if isinstance(self.subscription_name, Unset):
            subscription_name = UNSET
        else:
            subscription_name = self.subscription_name

        verified_at: None | str | Unset
        if isinstance(self.verified_at, Unset):
            verified_at = UNSET
        elif isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        verify_detail: None | str | Unset
        if isinstance(self.verify_detail, Unset):
            verify_detail = UNSET
        else:
            verify_detail = self.verify_detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entra_tenant_id": entra_tenant_id,
                "environment_id": environment_id,
                "id": id,
                "managed_identity_client_id": managed_identity_client_id,
                "managed_identity_resource_id": managed_identity_resource_id,
                "permission_manifest_version": permission_manifest_version,
                "subscription_id": subscription_id,
                "verify_state": verify_state,
            }
        )
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if subscription_name is not UNSET:
            field_dict["subscription_name"] = subscription_name
        if verified_at is not UNSET:
            field_dict["verified_at"] = verified_at
        if verify_detail is not UNSET:
            field_dict["verify_detail"] = verify_detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        entra_tenant_id = UUID(d.pop("entra_tenant_id"))

        environment_id = UUID(d.pop("environment_id"))

        id = UUID(d.pop("id"))

        managed_identity_client_id = UUID(d.pop("managed_identity_client_id"))

        managed_identity_resource_id = d.pop("managed_identity_resource_id")

        permission_manifest_version = d.pop("permission_manifest_version")

        subscription_id = UUID(d.pop("subscription_id"))

        verify_state = AzureVerifyState(d.pop("verify_state"))

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        def _parse_subscription_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subscription_name = _parse_subscription_name(d.pop("subscription_name", UNSET))

        def _parse_verified_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        verified_at = _parse_verified_at(d.pop("verified_at", UNSET))

        def _parse_verify_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        verify_detail = _parse_verify_detail(d.pop("verify_detail", UNSET))

        azure_connection = cls(
            entra_tenant_id=entra_tenant_id,
            environment_id=environment_id,
            id=id,
            managed_identity_client_id=managed_identity_client_id,
            managed_identity_resource_id=managed_identity_resource_id,
            permission_manifest_version=permission_manifest_version,
            subscription_id=subscription_id,
            verify_state=verify_state,
            revoked_at=revoked_at,
            subscription_name=subscription_name,
            verified_at=verified_at,
            verify_detail=verify_detail,
        )

        azure_connection.additional_properties = d
        return azure_connection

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
