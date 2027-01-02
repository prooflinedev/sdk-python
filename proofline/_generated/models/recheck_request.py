from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RecheckRequest")


@_attrs_define
class RecheckRequest:
    """A request to check a finding, a fix or an evidence record again.

    Attributes:
        id (UUID): The finding ID, fix application ID or evidence re-check ID. For a fix,
             supply the application UUID. Proofline looks up the GitHub pull request
             number or GitLab merge request IID from that application.
        subject (Literal['evidence'] | Literal['finding'] | Literal['fix']): What a re-check checks again.
        commit_sha (None | str | Unset): For a finding, the full SHA is required and must match the new live head
             of the pull request or merge request. For a fix, the expected SHA is
             optional. Proofline rejects a mismatch with the projected head of the
             open pull request or merge request. For evidence, omit this field.
    """

    id: UUID
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"]
    commit_sha: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        subject: Literal["evidence"] | Literal["finding"] | Literal["fix"]
        subject = self.subject

        commit_sha: None | str | Unset
        if isinstance(self.commit_sha, Unset):
            commit_sha = UNSET
        else:
            commit_sha = self.commit_sha

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "subject": subject,
            }
        )
        if commit_sha is not UNSET:
            field_dict["commit_sha"] = commit_sha

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        def _parse_subject(
            data: object,
        ) -> Literal["evidence"] | Literal["finding"] | Literal["fix"]:
            try:
                if not (type(data) is str and data == "finding"):
                    raise TypeError()
                componentsschemas_recheck_subject_type_0 = cast(Literal["finding"], data)
                if componentsschemas_recheck_subject_type_0 != "finding":
                    raise ValueError(
                        f"/components/schemas/RecheckSubject_type_0 must match const 'finding', got '{componentsschemas_recheck_subject_type_0}'"
                    )
                return componentsschemas_recheck_subject_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "fix"):
                    raise TypeError()
                componentsschemas_recheck_subject_type_1 = cast(Literal["fix"], data)
                if componentsschemas_recheck_subject_type_1 != "fix":
                    raise ValueError(
                        f"/components/schemas/RecheckSubject_type_1 must match const 'fix', got '{componentsschemas_recheck_subject_type_1}'"
                    )
                return componentsschemas_recheck_subject_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "evidence"):
                raise TypeError()
            componentsschemas_recheck_subject_type_2 = cast(Literal["evidence"], data)
            if componentsschemas_recheck_subject_type_2 != "evidence":
                raise ValueError(
                    f"/components/schemas/RecheckSubject_type_2 must match const 'evidence', got '{componentsschemas_recheck_subject_type_2}'"
                )
            return componentsschemas_recheck_subject_type_2

        subject = _parse_subject(d.pop("subject"))

        def _parse_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit_sha = _parse_commit_sha(d.pop("commit_sha", UNSET))

        recheck_request = cls(
            id=id,
            subject=subject,
            commit_sha=commit_sha,
        )

        return recheck_request
