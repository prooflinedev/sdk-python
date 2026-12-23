from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.untrusted import Untrusted


T = TypeVar("T", bound="ReviewFindingReference")


@_attrs_define
class ReviewFindingReference:
    """
    Attributes:
        kind (str):
        provenance_status (str):
        commit_sha (None | str | Unset):
        companion_repository (None | str | Unset):
        end_line (int | None | Unset):
        label (None | Unset | Untrusted):
        legacy_text (None | Unset | Untrusted):
        repository_path (None | Unset | Untrusted):
        start_line (int | None | Unset):
        url (None | str | Unset):
        workflow_attempt (int | None | Unset):
        workflow_run_id (int | None | Unset):
    """

    kind: str
    provenance_status: str
    commit_sha: None | str | Unset = UNSET
    companion_repository: None | str | Unset = UNSET
    end_line: int | None | Unset = UNSET
    label: None | Unset | Untrusted = UNSET
    legacy_text: None | Unset | Untrusted = UNSET
    repository_path: None | Unset | Untrusted = UNSET
    start_line: int | None | Unset = UNSET
    url: None | str | Unset = UNSET
    workflow_attempt: int | None | Unset = UNSET
    workflow_run_id: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        kind = self.kind

        provenance_status = self.provenance_status

        commit_sha: None | str | Unset
        if isinstance(self.commit_sha, Unset):
            commit_sha = UNSET
        else:
            commit_sha = self.commit_sha

        companion_repository: None | str | Unset
        if isinstance(self.companion_repository, Unset):
            companion_repository = UNSET
        else:
            companion_repository = self.companion_repository

        end_line: int | None | Unset
        if isinstance(self.end_line, Unset):
            end_line = UNSET
        else:
            end_line = self.end_line

        label: dict[str, Any] | None | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        elif isinstance(self.label, Untrusted):
            label = self.label.to_dict()
        else:
            label = self.label

        legacy_text: dict[str, Any] | None | Unset
        if isinstance(self.legacy_text, Unset):
            legacy_text = UNSET
        elif isinstance(self.legacy_text, Untrusted):
            legacy_text = self.legacy_text.to_dict()
        else:
            legacy_text = self.legacy_text

        repository_path: dict[str, Any] | None | Unset
        if isinstance(self.repository_path, Unset):
            repository_path = UNSET
        elif isinstance(self.repository_path, Untrusted):
            repository_path = self.repository_path.to_dict()
        else:
            repository_path = self.repository_path

        start_line: int | None | Unset
        if isinstance(self.start_line, Unset):
            start_line = UNSET
        else:
            start_line = self.start_line

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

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
                "kind": kind,
                "provenance_status": provenance_status,
            }
        )
        if commit_sha is not UNSET:
            field_dict["commit_sha"] = commit_sha
        if companion_repository is not UNSET:
            field_dict["companion_repository"] = companion_repository
        if end_line is not UNSET:
            field_dict["end_line"] = end_line
        if label is not UNSET:
            field_dict["label"] = label
        if legacy_text is not UNSET:
            field_dict["legacy_text"] = legacy_text
        if repository_path is not UNSET:
            field_dict["repository_path"] = repository_path
        if start_line is not UNSET:
            field_dict["start_line"] = start_line
        if url is not UNSET:
            field_dict["url"] = url
        if workflow_attempt is not UNSET:
            field_dict["workflow_attempt"] = workflow_attempt
        if workflow_run_id is not UNSET:
            field_dict["workflow_run_id"] = workflow_run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.untrusted import Untrusted  # noqa: PLC0415

        d = dict(src_dict)
        kind = d.pop("kind")

        provenance_status = d.pop("provenance_status")

        def _parse_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit_sha = _parse_commit_sha(d.pop("commit_sha", UNSET))

        def _parse_companion_repository(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        companion_repository = _parse_companion_repository(d.pop("companion_repository", UNSET))

        def _parse_end_line(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        end_line = _parse_end_line(d.pop("end_line", UNSET))

        def _parse_label(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                label_type_0 = Untrusted.from_dict(data)

                return label_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_legacy_text(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                legacy_text_type_0 = Untrusted.from_dict(data)

                return legacy_text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        legacy_text = _parse_legacy_text(d.pop("legacy_text", UNSET))

        def _parse_repository_path(data: object) -> None | Unset | Untrusted:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                repository_path_type_0 = Untrusted.from_dict(data)

                return repository_path_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Untrusted, data)

        repository_path = _parse_repository_path(d.pop("repository_path", UNSET))

        def _parse_start_line(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        start_line = _parse_start_line(d.pop("start_line", UNSET))

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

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

        review_finding_reference = cls(
            kind=kind,
            provenance_status=provenance_status,
            commit_sha=commit_sha,
            companion_repository=companion_repository,
            end_line=end_line,
            label=label,
            legacy_text=legacy_text,
            repository_path=repository_path,
            start_line=start_line,
            url=url,
            workflow_attempt=workflow_attempt,
            workflow_run_id=workflow_run_id,
        )

        review_finding_reference.additional_properties = d
        return review_finding_reference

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
