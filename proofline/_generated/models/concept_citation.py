from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConceptCitation")


@_attrs_define
class ConceptCitation:
    """An OKF reference tuple: one World concept at the question's snapshot,
    with the assertions and evidence it compiles.

       Attributes:
           assertion_ids (list[str]):
           bundle_digest (str):
           concept_digest (str):
           concept_id (str):
           evidence_ids (list[str]):
           snapshot_id (str):
           workspace (str):
    """

    assertion_ids: list[str]
    bundle_digest: str
    concept_digest: str
    concept_id: str
    evidence_ids: list[str]
    snapshot_id: str
    workspace: str

    def to_dict(self) -> dict[str, Any]:
        assertion_ids = self.assertion_ids

        bundle_digest = self.bundle_digest

        concept_digest = self.concept_digest

        concept_id = self.concept_id

        evidence_ids = self.evidence_ids

        snapshot_id = self.snapshot_id

        workspace = self.workspace

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "assertion_ids": assertion_ids,
                "bundle_digest": bundle_digest,
                "concept_digest": concept_digest,
                "concept_id": concept_id,
                "evidence_ids": evidence_ids,
                "snapshot_id": snapshot_id,
                "workspace": workspace,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assertion_ids = cast(list[str], d.pop("assertion_ids"))

        bundle_digest = d.pop("bundle_digest")

        concept_digest = d.pop("concept_digest")

        concept_id = d.pop("concept_id")

        evidence_ids = cast(list[str], d.pop("evidence_ids"))

        snapshot_id = d.pop("snapshot_id")

        workspace = d.pop("workspace")

        concept_citation = cls(
            assertion_ids=assertion_ids,
            bundle_digest=bundle_digest,
            concept_digest=concept_digest,
            concept_id=concept_id,
            evidence_ids=evidence_ids,
            snapshot_id=snapshot_id,
            workspace=workspace,
        )

        return concept_citation
