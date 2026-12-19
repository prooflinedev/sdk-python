from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CoverageReportSourceType0")


@_attrs_define
class CoverageReportSourceType0:
    """The named artifact of a completed run of one GitHub Actions workflow.

    Attributes:
        artifact_name (str): The exact artifact name.
        kind (Literal['ACTIONS_ARTIFACT']):
        workflow_id (int): The workflow's stable GitHub id, which a rename keeps.
    """

    artifact_name: str
    kind: Literal["ACTIONS_ARTIFACT"]
    workflow_id: int

    def to_dict(self) -> dict[str, Any]:
        artifact_name = self.artifact_name

        kind = self.kind

        workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "artifact_name": artifact_name,
                "kind": kind,
                "workflow_id": workflow_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        artifact_name = d.pop("artifact_name")

        kind = cast(Literal["ACTIONS_ARTIFACT"], d.pop("kind"))
        if kind != "ACTIONS_ARTIFACT":
            raise ValueError(f"kind must match const 'ACTIONS_ARTIFACT', got '{kind}'")

        workflow_id = d.pop("workflow_id")

        coverage_report_source_type_0 = cls(
            artifact_name=artifact_name,
            kind=kind,
            workflow_id=workflow_id,
        )

        return coverage_report_source_type_0
