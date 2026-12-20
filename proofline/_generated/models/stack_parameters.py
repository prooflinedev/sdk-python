from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StackParameters")


@_attrs_define
class StackParameters:
    """The template parameters Proofline issues for one connection, named exactly as
    the template declares them so a value the customer reads across is
    unambiguous. `ProoflineExpectedAccountId` is present whenever the connection
    already names its target AWS account, activating the template's
    `TargetAccount` rule so CloudFormation refuses another account before
    creating the role.

       Attributes:
           proofline_connection_id (UUID):
           proofline_external_id (str):
           proofline_trusted_principal (str):
           proofline_expected_account_id (None | str | Unset):
    """

    proofline_connection_id: UUID
    proofline_external_id: str
    proofline_trusted_principal: str
    proofline_expected_account_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        proofline_connection_id = str(self.proofline_connection_id)

        proofline_external_id = self.proofline_external_id

        proofline_trusted_principal = self.proofline_trusted_principal

        proofline_expected_account_id: None | str | Unset
        if isinstance(self.proofline_expected_account_id, Unset):
            proofline_expected_account_id = UNSET
        else:
            proofline_expected_account_id = self.proofline_expected_account_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ProoflineConnectionId": proofline_connection_id,
                "ProoflineExternalId": proofline_external_id,
                "ProoflineTrustedPrincipal": proofline_trusted_principal,
            }
        )
        if proofline_expected_account_id is not UNSET:
            field_dict["ProoflineExpectedAccountId"] = proofline_expected_account_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        proofline_connection_id = UUID(d.pop("ProoflineConnectionId"))

        proofline_external_id = d.pop("ProoflineExternalId")

        proofline_trusted_principal = d.pop("ProoflineTrustedPrincipal")

        def _parse_proofline_expected_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        proofline_expected_account_id = _parse_proofline_expected_account_id(
            d.pop("ProoflineExpectedAccountId", UNSET)
        )

        stack_parameters = cls(
            proofline_connection_id=proofline_connection_id,
            proofline_external_id=proofline_external_id,
            proofline_trusted_principal=proofline_trusted_principal,
            proofline_expected_account_id=proofline_expected_account_id,
        )

        stack_parameters.additional_properties = d
        return stack_parameters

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
