from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.found_review_audit_mode import FoundReviewAuditMode
from ..models.found_review_kind import FoundReviewKind
from ..models.found_review_status import FoundReviewStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="FoundReview")


@_attrs_define
class FoundReview:
    """A review a repository lookup found.

    Attributes:
        id (UUID):
        kind (FoundReviewKind):
        status (FoundReviewStatus):
        audit_mode (FoundReviewAuditMode | None | Unset): Present only when the review is a whole-repository review.
        head_commit_sha (None | str | Unset):
        pull_request_number (int | None | Unset):
    """

    id: UUID
    kind: FoundReviewKind
    status: FoundReviewStatus
    audit_mode: FoundReviewAuditMode | None | Unset = UNSET
    head_commit_sha: None | str | Unset = UNSET
    pull_request_number: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        status = self.status.value

        audit_mode: None | str | Unset
        if isinstance(self.audit_mode, Unset):
            audit_mode = UNSET
        elif isinstance(self.audit_mode, FoundReviewAuditMode):
            audit_mode = self.audit_mode.value
        else:
            audit_mode = self.audit_mode

        head_commit_sha: None | str | Unset
        if isinstance(self.head_commit_sha, Unset):
            head_commit_sha = UNSET
        else:
            head_commit_sha = self.head_commit_sha

        pull_request_number: int | None | Unset
        if isinstance(self.pull_request_number, Unset):
            pull_request_number = UNSET
        else:
            pull_request_number = self.pull_request_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "status": status,
            }
        )
        if audit_mode is not UNSET:
            field_dict["audit_mode"] = audit_mode
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha
        if pull_request_number is not UNSET:
            field_dict["pull_request_number"] = pull_request_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = FoundReviewKind(d.pop("kind"))

        status = FoundReviewStatus(d.pop("status"))

        def _parse_audit_mode(data: object) -> FoundReviewAuditMode | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                audit_mode_type_0 = FoundReviewAuditMode(data)

                return audit_mode_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FoundReviewAuditMode | None | Unset, data)

        audit_mode = _parse_audit_mode(d.pop("audit_mode", UNSET))

        def _parse_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_sha = _parse_head_commit_sha(d.pop("head_commit_sha", UNSET))

        def _parse_pull_request_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pull_request_number = _parse_pull_request_number(d.pop("pull_request_number", UNSET))

        found_review = cls(
            id=id,
            kind=kind,
            status=status,
            audit_mode=audit_mode,
            head_commit_sha=head_commit_sha,
            pull_request_number=pull_request_number,
        )

        found_review.additional_properties = d
        return found_review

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
