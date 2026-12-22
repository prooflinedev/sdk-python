from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.reviewed_subject_kind import ReviewedSubjectKind
from ..models.reviewed_subject_role import ReviewedSubjectRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReviewedSubject")


@_attrs_define
class ReviewedSubject:
    """
    Attributes:
        id (UUID):
        kind (ReviewedSubjectKind):
        role (ReviewedSubjectRole):
        artifact_digest (None | str | Unset):
        commit_sha (None | str | Unset):
        patch_digest (None | str | Unset):
        repository_id (None | Unset | UUID):
        workflow_attempt (int | None | Unset):
        workflow_run_id (int | None | Unset):
    """

    id: UUID
    kind: ReviewedSubjectKind
    role: ReviewedSubjectRole
    artifact_digest: None | str | Unset = UNSET
    commit_sha: None | str | Unset = UNSET
    patch_digest: None | str | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    workflow_attempt: int | None | Unset = UNSET
    workflow_run_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        role = self.role.value

        artifact_digest: None | str | Unset
        if isinstance(self.artifact_digest, Unset):
            artifact_digest = UNSET
        else:
            artifact_digest = self.artifact_digest

        commit_sha: None | str | Unset
        if isinstance(self.commit_sha, Unset):
            commit_sha = UNSET
        else:
            commit_sha = self.commit_sha

        patch_digest: None | str | Unset
        if isinstance(self.patch_digest, Unset):
            patch_digest = UNSET
        else:
            patch_digest = self.patch_digest

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        workflow_attempt: int | None | Unset
        if isinstance(self.workflow_attempt, Unset):
            workflow_attempt = UNSET
        else:
            workflow_attempt = self.workflow_attempt

        workflow_run_id: int | None | Unset
        if isinstance(self.workflow_run_id, Unset):
            workflow_run_id = UNSET
        else:
            workflow_run_id = self.workflow_run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "role": role,
            }
        )
        if artifact_digest is not UNSET:
            field_dict["artifact_digest"] = artifact_digest
        if commit_sha is not UNSET:
            field_dict["commit_sha"] = commit_sha
        if patch_digest is not UNSET:
            field_dict["patch_digest"] = patch_digest
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if workflow_attempt is not UNSET:
            field_dict["workflow_attempt"] = workflow_attempt
        if workflow_run_id is not UNSET:
            field_dict["workflow_run_id"] = workflow_run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = ReviewedSubjectKind(d.pop("kind"))

        role = ReviewedSubjectRole(d.pop("role"))

        def _parse_artifact_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        artifact_digest = _parse_artifact_digest(d.pop("artifact_digest", UNSET))

        def _parse_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit_sha = _parse_commit_sha(d.pop("commit_sha", UNSET))

        def _parse_patch_digest(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        patch_digest = _parse_patch_digest(d.pop("patch_digest", UNSET))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        def _parse_workflow_attempt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        workflow_attempt = _parse_workflow_attempt(d.pop("workflow_attempt", UNSET))

        def _parse_workflow_run_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        workflow_run_id = _parse_workflow_run_id(d.pop("workflow_run_id", UNSET))

        reviewed_subject = cls(
            id=id,
            kind=kind,
            role=role,
            artifact_digest=artifact_digest,
            commit_sha=commit_sha,
            patch_digest=patch_digest,
            repository_id=repository_id,
            workflow_attempt=workflow_attempt,
            workflow_run_id=workflow_run_id,
        )

        reviewed_subject.additional_properties = d
        return reviewed_subject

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
