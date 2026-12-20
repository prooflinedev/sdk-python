from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sso_connection_status import SsoConnectionStatus
from ..models.sso_subject_claim import SsoSubjectClaim

T = TypeVar("T", bound="SsoConnectionView")


@_attrs_define
class SsoConnectionView:
    """
    Attributes:
        callback_url (str):
        client_id (str):
        display_name (str):
        enforced (bool): The organization requires a live assertion from this connection.
        id (UUID):
        issuer (str):
        organization_id (UUID):
        signed_in (bool): The reading browser session holds a live assertion from this connection.
        status (SsoConnectionStatus):
        subject_claim (SsoSubjectClaim): Which verified ID-token claim is the SSO subject. `OID` is Entra's
             per-tenant object ID, admitted only for a single-tenant Entra v2 issuer.
        version (int):
    """

    callback_url: str
    client_id: str
    display_name: str
    enforced: bool
    id: UUID
    issuer: str
    organization_id: UUID
    signed_in: bool
    status: SsoConnectionStatus
    subject_claim: SsoSubjectClaim
    version: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        callback_url = self.callback_url

        client_id = self.client_id

        display_name = self.display_name

        enforced = self.enforced

        id = str(self.id)

        issuer = self.issuer

        organization_id = str(self.organization_id)

        signed_in = self.signed_in

        status = self.status.value

        subject_claim = self.subject_claim.value

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "callback_url": callback_url,
                "client_id": client_id,
                "display_name": display_name,
                "enforced": enforced,
                "id": id,
                "issuer": issuer,
                "organization_id": organization_id,
                "signed_in": signed_in,
                "status": status,
                "subject_claim": subject_claim,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        callback_url = d.pop("callback_url")

        client_id = d.pop("client_id")

        display_name = d.pop("display_name")

        enforced = d.pop("enforced")

        id = UUID(d.pop("id"))

        issuer = d.pop("issuer")

        organization_id = UUID(d.pop("organization_id"))

        signed_in = d.pop("signed_in")

        status = SsoConnectionStatus(d.pop("status"))

        subject_claim = SsoSubjectClaim(d.pop("subject_claim"))

        version = d.pop("version")

        sso_connection_view = cls(
            callback_url=callback_url,
            client_id=client_id,
            display_name=display_name,
            enforced=enforced,
            id=id,
            issuer=issuer,
            organization_id=organization_id,
            signed_in=signed_in,
            status=status,
            subject_claim=subject_claim,
            version=version,
        )

        sso_connection_view.additional_properties = d
        return sso_connection_view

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
