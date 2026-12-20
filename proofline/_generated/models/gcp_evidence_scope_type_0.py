from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GcpEvidenceScopeType0")


@_attrs_define
class GcpEvidenceScopeType0:
    """
    Attributes:
        created_after (str): Inclusive history boundary, expressed as an exact UTC second.
        kind (Literal['GCP_CLOUD_BUILD']):
        location (str):
        declared_source_revision_substitution (None | str | Unset): Caller-declared metadata, never authoritative source
            provenance.
    """

    created_after: str
    kind: Literal["GCP_CLOUD_BUILD"]
    location: str
    declared_source_revision_substitution: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        created_after = self.created_after

        kind = self.kind

        location = self.location

        declared_source_revision_substitution: None | str | Unset
        if isinstance(self.declared_source_revision_substitution, Unset):
            declared_source_revision_substitution = UNSET
        else:
            declared_source_revision_substitution = self.declared_source_revision_substitution

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "created_after": created_after,
                "kind": kind,
                "location": location,
            }
        )
        if declared_source_revision_substitution is not UNSET:
            field_dict["declared_source_revision_substitution"] = (
                declared_source_revision_substitution
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_after = d.pop("created_after")

        kind = cast(Literal["GCP_CLOUD_BUILD"], d.pop("kind"))
        if kind != "GCP_CLOUD_BUILD":
            raise ValueError(f"kind must match const 'GCP_CLOUD_BUILD', got '{kind}'")

        location = d.pop("location")

        def _parse_declared_source_revision_substitution(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        declared_source_revision_substitution = _parse_declared_source_revision_substitution(
            d.pop("declared_source_revision_substitution", UNSET)
        )

        gcp_evidence_scope_type_0 = cls(
            created_after=created_after,
            kind=kind,
            location=location,
            declared_source_revision_substitution=declared_source_revision_substitution,
        )

        return gcp_evidence_scope_type_0
