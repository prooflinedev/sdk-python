from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_status_type_0 import DocumentStatusType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.architecture_deployed_commit import ArchitectureDeployedCommit
    from ..models.architecture_section import ArchitectureSection


T = TypeVar("T", bound="ArchitectureDocument")


@_attrs_define
class ArchitectureDocument:
    """
    Attributes:
        deployed_commits (list[ArchitectureDeployedCommit]):
        document_id (UUID):
        environment_id (UUID):
        generator_version (str):
        incomplete_reasons (list[str]):
        sections (list[ArchitectureSection]):
        status (DocumentStatusType0 | Literal['COMPLETED'] | Literal['INCOMPLETE']):
        world_snapshot_id (UUID):
        finished_at (datetime.datetime | None | Unset):
        topology_receipt_digest (None | str | Unset):
    """

    deployed_commits: list[ArchitectureDeployedCommit]
    document_id: UUID
    environment_id: UUID
    generator_version: str
    incomplete_reasons: list[str]
    sections: list[ArchitectureSection]
    status: DocumentStatusType0 | Literal["COMPLETED"] | Literal["INCOMPLETE"]
    world_snapshot_id: UUID
    finished_at: datetime.datetime | None | Unset = UNSET
    topology_receipt_digest: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        deployed_commits = []
        for deployed_commits_item_data in self.deployed_commits:
            deployed_commits_item = deployed_commits_item_data.to_dict()
            deployed_commits.append(deployed_commits_item)

        document_id = str(self.document_id)

        environment_id = str(self.environment_id)

        generator_version = self.generator_version

        incomplete_reasons = self.incomplete_reasons

        sections = []
        for sections_item_data in self.sections:
            sections_item = sections_item_data.to_dict()
            sections.append(sections_item)

        status: Literal["COMPLETED"] | Literal["INCOMPLETE"] | str
        if isinstance(self.status, DocumentStatusType0):
            status = self.status.value
        else:
            status = self.status

        world_snapshot_id = str(self.world_snapshot_id)

        finished_at: None | str | Unset
        if isinstance(self.finished_at, Unset):
            finished_at = UNSET
        elif isinstance(self.finished_at, datetime.datetime):
            finished_at = self.finished_at.isoformat()
        else:
            finished_at = self.finished_at

        topology_receipt_digest: None | str | Unset
        if isinstance(self.topology_receipt_digest, Unset):
            topology_receipt_digest = UNSET
        else:
            topology_receipt_digest = self.topology_receipt_digest

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "deployed_commits": deployed_commits,
                "document_id": document_id,
                "environment_id": environment_id,
                "generator_version": generator_version,
                "incomplete_reasons": incomplete_reasons,
                "sections": sections,
                "status": status,
                "world_snapshot_id": world_snapshot_id,
            }
        )
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if topology_receipt_digest is not UNSET:
            field_dict["topology_receipt_digest"] = topology_receipt_digest

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.architecture_deployed_commit import ArchitectureDeployedCommit  # noqa: PLC0415
        from ..models.architecture_section import ArchitectureSection  # noqa: PLC0415

        d = dict(src_dict)
        deployed_commits = []
        _deployed_commits = d.pop("deployed_commits")
        for deployed_commits_item_data in _deployed_commits:
            deployed_commits_item = ArchitectureDeployedCommit.from_dict(deployed_commits_item_data)

            deployed_commits.append(deployed_commits_item)

        document_id = UUID(d.pop("document_id"))

        environment_id = UUID(d.pop("environment_id"))

        generator_version = d.pop("generator_version")

        incomplete_reasons = cast(list[str], d.pop("incomplete_reasons"))

        sections = []
        _sections = d.pop("sections")
        for sections_item_data in _sections:
            sections_item = ArchitectureSection.from_dict(sections_item_data)

            sections.append(sections_item)

        def _parse_status(
            data: object,
        ) -> DocumentStatusType0 | Literal["COMPLETED"] | Literal["INCOMPLETE"]:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_document_status_type_0 = DocumentStatusType0(data)

                return componentsschemas_document_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "COMPLETED"):
                    raise TypeError()
                componentsschemas_document_status_type_1 = cast(Literal["COMPLETED"], data)
                if componentsschemas_document_status_type_1 != "COMPLETED":
                    raise ValueError(
                        f"/components/schemas/DocumentStatus_type_1 must match const 'COMPLETED', got '{componentsschemas_document_status_type_1}'"
                    )
                return componentsschemas_document_status_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "INCOMPLETE"):
                raise TypeError()
            componentsschemas_document_status_type_2 = cast(Literal["INCOMPLETE"], data)
            if componentsschemas_document_status_type_2 != "INCOMPLETE":
                raise ValueError(
                    f"/components/schemas/DocumentStatus_type_2 must match const 'INCOMPLETE', got '{componentsschemas_document_status_type_2}'"
                )
            return componentsschemas_document_status_type_2

        status = _parse_status(d.pop("status"))

        world_snapshot_id = UUID(d.pop("world_snapshot_id"))

        def _parse_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        finished_at = _parse_finished_at(d.pop("finished_at", UNSET))

        def _parse_topology_receipt_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        topology_receipt_digest = _parse_topology_receipt_digest(
            d.pop("topology_receipt_digest", UNSET)
        )

        architecture_document = cls(
            deployed_commits=deployed_commits,
            document_id=document_id,
            environment_id=environment_id,
            generator_version=generator_version,
            incomplete_reasons=incomplete_reasons,
            sections=sections,
            status=status,
            world_snapshot_id=world_snapshot_id,
            finished_at=finished_at,
            topology_receipt_digest=topology_receipt_digest,
        )

        architecture_document.additional_properties = d
        return architecture_document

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
