from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.release_artifact_format_v2 import ReleaseArtifactFormatV2
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReleaseArtifactSelectorV2")


@_attrs_define
class ReleaseArtifactSelectorV2:
    """
    Attributes:
        workflow_id (int):
        artifact_format (ReleaseArtifactFormatV2 | Unset):  Default: ReleaseArtifactFormatV2.APPLICATION_RELEASE.
        failure_evidence (bool | Unset):  Default: False.
    """

    workflow_id: int
    artifact_format: ReleaseArtifactFormatV2 | Unset = ReleaseArtifactFormatV2.APPLICATION_RELEASE
    failure_evidence: bool | Unset = False
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        workflow_id = self.workflow_id

        artifact_format: str | Unset = UNSET
        if not isinstance(self.artifact_format, Unset):
            artifact_format = self.artifact_format.value

        failure_evidence = self.failure_evidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "workflow_id": workflow_id,
            }
        )
        if artifact_format is not UNSET:
            field_dict["artifact_format"] = artifact_format
        if failure_evidence is not UNSET:
            field_dict["failure_evidence"] = failure_evidence

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        workflow_id = d.pop("workflow_id")

        _artifact_format = d.pop("artifact_format", UNSET)
        artifact_format: ReleaseArtifactFormatV2 | Unset
        if isinstance(_artifact_format, Unset):
            artifact_format = UNSET
        else:
            artifact_format = ReleaseArtifactFormatV2(_artifact_format)

        failure_evidence = d.pop("failure_evidence", UNSET)

        release_artifact_selector_v2 = cls(
            workflow_id=workflow_id,
            artifact_format=artifact_format,
            failure_evidence=failure_evidence,
        )

        release_artifact_selector_v2.additional_properties = d
        return release_artifact_selector_v2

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
