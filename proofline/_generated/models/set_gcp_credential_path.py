from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetGcpCredentialPath")


@_attrs_define
class SetGcpCredentialPath:
    """The identity an administrator states their project now trusts for one
    connection.

       Attributes:
           credential_path (Literal['AWS_FEDERATION'] | Literal['DEPLOYMENT_SERVICE_ACCOUNT']): Which identity a
               connection's project trusts.

                Stored on the connection because it is a fact about the customer's project,
                written there by the installer its administrator applied. It is never
                chosen by the deployment for all connections at once, and never by what a
                caller sends: the broker and the verifier read it from the row they
                authorized. An administrator moves it with [`set_credential_path`], which
                records their statement about their own project.
    """

    credential_path: Literal["AWS_FEDERATION"] | Literal["DEPLOYMENT_SERVICE_ACCOUNT"]

    def to_dict(self) -> dict[str, Any]:
        credential_path: Literal["AWS_FEDERATION"] | Literal["DEPLOYMENT_SERVICE_ACCOUNT"]
        credential_path = self.credential_path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "credential_path": credential_path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_credential_path(
            data: object,
        ) -> Literal["AWS_FEDERATION"] | Literal["DEPLOYMENT_SERVICE_ACCOUNT"]:
            try:
                if not (type(data) is str and data == "AWS_FEDERATION"):
                    raise TypeError()
                componentsschemas_credential_path_type_0 = cast(Literal["AWS_FEDERATION"], data)
                if componentsschemas_credential_path_type_0 != "AWS_FEDERATION":
                    raise ValueError(
                        f"/components/schemas/CredentialPath_type_0 must match const 'AWS_FEDERATION', got '{componentsschemas_credential_path_type_0}'"
                    )
                return componentsschemas_credential_path_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "DEPLOYMENT_SERVICE_ACCOUNT"):
                raise TypeError()
            componentsschemas_credential_path_type_1 = cast(
                Literal["DEPLOYMENT_SERVICE_ACCOUNT"], data
            )
            if componentsschemas_credential_path_type_1 != "DEPLOYMENT_SERVICE_ACCOUNT":
                raise ValueError(
                    f"/components/schemas/CredentialPath_type_1 must match const 'DEPLOYMENT_SERVICE_ACCOUNT', got '{componentsschemas_credential_path_type_1}'"
                )
            return componentsschemas_credential_path_type_1

        credential_path = _parse_credential_path(d.pop("credential_path"))

        set_gcp_credential_path = cls(
            credential_path=credential_path,
        )

        return set_gcp_credential_path
