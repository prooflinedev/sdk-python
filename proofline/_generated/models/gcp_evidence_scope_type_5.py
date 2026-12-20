from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GcpEvidenceScopeType5")


@_attrs_define
class GcpEvidenceScopeType5:
    """Exact Cloud SQL instances in one region. Nothing is listed: setup
    verification reads each named instance's configuration directly.

       Attributes:
           instances (list[str]): Exact instance names, between 1 and 64, each unique.
           kind (Literal['GCP_CLOUD_SQL']):
           region (str): A Cloud SQL region. An instance is regional, so this is a region
                and never a zone, even for an instance pinned to one.
    """

    instances: list[str]
    kind: Literal["GCP_CLOUD_SQL"]
    region: str

    def to_dict(self) -> dict[str, Any]:
        instances = self.instances

        kind = self.kind

        region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "instances": instances,
                "kind": kind,
                "region": region,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instances = cast(list[str], d.pop("instances"))

        kind = cast(Literal["GCP_CLOUD_SQL"], d.pop("kind"))
        if kind != "GCP_CLOUD_SQL":
            raise ValueError(f"kind must match const 'GCP_CLOUD_SQL', got '{kind}'")

        region = d.pop("region")

        gcp_evidence_scope_type_5 = cls(
            instances=instances,
            kind=kind,
            region=region,
        )

        return gcp_evidence_scope_type_5
