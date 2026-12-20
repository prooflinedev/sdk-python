from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GcpEvidenceScopeType1")


@_attrs_define
class GcpEvidenceScopeType1:
    """
    Attributes:
        kind (Literal['GCP_ARTIFACT_REGISTRY']):
        location (str):
        repositories (list[str]):
        index_manifest_evidence (bool | Unset):  Default: False.
    """

    kind: Literal["GCP_ARTIFACT_REGISTRY"]
    location: str
    repositories: list[str]
    index_manifest_evidence: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind

        location = self.location

        repositories = self.repositories

        index_manifest_evidence = self.index_manifest_evidence

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "location": location,
                "repositories": repositories,
            }
        )
        if index_manifest_evidence is not UNSET:
            field_dict["index_manifest_evidence"] = index_manifest_evidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = cast(Literal["GCP_ARTIFACT_REGISTRY"], d.pop("kind"))
        if kind != "GCP_ARTIFACT_REGISTRY":
            raise ValueError(f"kind must match const 'GCP_ARTIFACT_REGISTRY', got '{kind}'")

        location = d.pop("location")

        repositories = cast(list[str], d.pop("repositories"))

        index_manifest_evidence = d.pop("index_manifest_evidence", UNSET)

        gcp_evidence_scope_type_1 = cls(
            kind=kind,
            location=location,
            repositories=repositories,
            index_manifest_evidence=index_manifest_evidence,
        )

        return gcp_evidence_scope_type_1
