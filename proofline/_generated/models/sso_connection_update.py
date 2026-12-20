from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.sso_subject_claim import SsoSubjectClaim
from ..types import UNSET, Unset

T = TypeVar("T", bound="SsoConnectionUpdate")


@_attrs_define
class SsoConnectionUpdate:
    """
    Attributes:
        client_id (str):
        client_secret (str):
        display_name (str):
        issuer (str):
        version (int): Zero creates a connection. Updates name the currently displayed version.
        subject_claim (None | SsoSubjectClaim | Unset): Omitted keeps the current claim, or `SUB` for a new connection.
             Changing it is an identity change and revokes every active link.
    """

    client_id: str
    client_secret: str
    display_name: str
    issuer: str
    version: int
    subject_claim: None | SsoSubjectClaim | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        client_id = self.client_id

        client_secret = self.client_secret

        display_name = self.display_name

        issuer = self.issuer

        version = self.version

        subject_claim: None | str | Unset
        if isinstance(self.subject_claim, Unset):
            subject_claim = UNSET
        elif isinstance(self.subject_claim, SsoSubjectClaim):
            subject_claim = self.subject_claim.value
        else:
            subject_claim = self.subject_claim

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "client_id": client_id,
                "client_secret": client_secret,
                "display_name": display_name,
                "issuer": issuer,
                "version": version,
            }
        )
        if subject_claim is not UNSET:
            field_dict["subject_claim"] = subject_claim

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        client_id = d.pop("client_id")

        client_secret = d.pop("client_secret")

        display_name = d.pop("display_name")

        issuer = d.pop("issuer")

        version = d.pop("version")

        def _parse_subject_claim(data: object) -> None | SsoSubjectClaim | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                subject_claim_type_0 = SsoSubjectClaim(data)

                return subject_claim_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SsoSubjectClaim | Unset, data)

        subject_claim = _parse_subject_claim(d.pop("subject_claim", UNSET))

        sso_connection_update = cls(
            client_id=client_id,
            client_secret=client_secret,
            display_name=display_name,
            issuer=issuer,
            version=version,
            subject_claim=subject_claim,
        )

        return sso_connection_update
