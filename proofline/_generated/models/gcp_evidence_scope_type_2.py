from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GcpEvidenceScopeType2")


@_attrs_define
class GcpEvidenceScopeType2:
    """Exact Cloud Run services in one region. Nothing is listed: the
    installer grants reads on each named service and its revisions, and
    setup verification reads each named service.

       Attributes:
           kind (Literal['GCP_CLOUD_RUN']):
           location (str): A Cloud Run region. Cloud Run has no global or multi-region location.
           services (list[str]): Exact service ids, between 1 and 64, each unique.
           contract_version_label (None | str | Unset): The one label key that declares a service's API contract version.
                Deployment configuration only, never code identity. Stored operator
                input; no current read uses it.
           supported_contract_versions (list[str] | Unset): The closed set of values that label may take. Required together
                with the label and refused without it.
    """

    kind: Literal["GCP_CLOUD_RUN"]
    location: str
    services: list[str]
    contract_version_label: None | str | Unset = UNSET
    supported_contract_versions: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        location = self.location

        services = self.services

        contract_version_label: None | str | Unset
        if isinstance(self.contract_version_label, Unset):
            contract_version_label = UNSET
        else:
            contract_version_label = self.contract_version_label

        supported_contract_versions: list[str] | Unset = UNSET
        if not isinstance(self.supported_contract_versions, Unset):
            supported_contract_versions = self.supported_contract_versions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "location": location,
                "services": services,
            }
        )
        if contract_version_label is not UNSET:
            field_dict["contract_version_label"] = contract_version_label
        if supported_contract_versions is not UNSET:
            field_dict["supported_contract_versions"] = supported_contract_versions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["GCP_CLOUD_RUN"], d.pop("kind"))
        if kind != "GCP_CLOUD_RUN":
            raise ValueError(f"kind must match const 'GCP_CLOUD_RUN', got '{kind}'")

        location = d.pop("location")

        services = cast(list[str], d.pop("services"))

        def _parse_contract_version_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_version_label = _parse_contract_version_label(
            d.pop("contract_version_label", UNSET)
        )

        supported_contract_versions = cast(list[str], d.pop("supported_contract_versions", UNSET))

        gcp_evidence_scope_type_2 = cls(
            kind=kind,
            location=location,
            services=services,
            contract_version_label=contract_version_label,
            supported_contract_versions=supported_contract_versions,
        )

        return gcp_evidence_scope_type_2
