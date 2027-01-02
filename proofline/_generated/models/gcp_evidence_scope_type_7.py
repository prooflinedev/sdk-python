from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GcpEvidenceScopeType7")


@_attrs_define
class GcpEvidenceScopeType7:
    """Scheduled inventory of the connection's whole Google Cloud project,
    read through the service account Proofline names for the connection.

       Attributes:
           kind (Literal['GCP_INVENTORY']):
    """

    kind: Literal["GCP_INVENTORY"]

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["GCP_INVENTORY"], d.pop("kind"))
        if kind != "GCP_INVENTORY":
            raise ValueError(f"kind must match const 'GCP_INVENTORY', got '{kind}'")

        gcp_evidence_scope_type_7 = cls(
            kind=kind,
        )

        return gcp_evidence_scope_type_7
