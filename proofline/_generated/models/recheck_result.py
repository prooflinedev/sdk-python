from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.recheck_record import RecheckRecord


T = TypeVar("T", bound="RecheckResult")


@_attrs_define
class RecheckResult:
    """One re-check of one subject.

    Attributes:
        commit_sha (str): The pull request or merge request head checked in this attempt. For a
             finding, this is the new head the review checked. For a fix, it is the
             head the investigation checked. For evidence, it is the reviewed commit.
        outcome (Literal['found'] | Literal['not_established'] | Literal['not_found'] | Literal['pending']): The one
            result of a re-check.
        started_at (datetime.datetime):
        subject (Literal['evidence'] | Literal['finding'] | Literal['fix']): What a re-check checks again.
        subject_id (UUID): The finding ID, fix application ID or evidence re-check ID. For a fix,
             this UUID identifies the application that stores the GitHub pull request
             number or GitLab merge request IID.
        reason (None | str | Unset): The engine's own answer or the cause of `not_established`, such as
             `STILL_PRESENT`, `NO_COUNTEREXAMPLE` or `NOT_REVERIFIED_BY_REVIEW`.
        record (None | RecheckRecord | Unset): The record that decides the outcome; absent while an evidence
             re-check a collection started has not written.
    """

    commit_sha: str
    outcome: (
        Literal["found"] | Literal["not_established"] | Literal["not_found"] | Literal["pending"]
    )
    started_at: datetime.datetime
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"]
    subject_id: UUID
    reason: None | str | Unset = UNSET
    record: None | RecheckRecord | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.recheck_record import RecheckRecord  # noqa: PLC0415

        commit_sha = self.commit_sha

        outcome: (
            Literal["found"]
            | Literal["not_established"]
            | Literal["not_found"]
            | Literal["pending"]
        )
        outcome = self.outcome

        started_at = self.started_at.isoformat()

        subject: Literal["evidence"] | Literal["finding"] | Literal["fix"]
        subject = self.subject

        subject_id = str(self.subject_id)

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        record: dict[str, Any] | None | Unset
        if isinstance(self.record, Unset):
            record = UNSET
        elif isinstance(self.record, RecheckRecord):
            record = self.record.to_dict()
        else:
            record = self.record

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "commit_sha": commit_sha,
                "outcome": outcome,
                "started_at": started_at,
                "subject": subject,
                "subject_id": subject_id,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason
        if record is not UNSET:
            field_dict["record"] = record

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recheck_record import RecheckRecord  # noqa: PLC0415

        d = dict(src_dict)
        commit_sha = d.pop("commit_sha")

        def _parse_outcome(
            data: object,
        ) -> (
            Literal["found"]
            | Literal["not_established"]
            | Literal["not_found"]
            | Literal["pending"]
        ):
            try:
                if not (type(data) is str and data == "pending"):
                    raise TypeError()
                componentsschemas_recheck_outcome_type_0 = cast(Literal["pending"], data)
                if componentsschemas_recheck_outcome_type_0 != "pending":
                    raise ValueError(
                        f"/components/schemas/RecheckOutcome_type_0 must match const 'pending', got '{componentsschemas_recheck_outcome_type_0}'"
                    )
                return componentsschemas_recheck_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "found"):
                    raise TypeError()
                componentsschemas_recheck_outcome_type_1 = cast(Literal["found"], data)
                if componentsschemas_recheck_outcome_type_1 != "found":
                    raise ValueError(
                        f"/components/schemas/RecheckOutcome_type_1 must match const 'found', got '{componentsschemas_recheck_outcome_type_1}'"
                    )
                return componentsschemas_recheck_outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "not_found"):
                    raise TypeError()
                componentsschemas_recheck_outcome_type_2 = cast(Literal["not_found"], data)
                if componentsschemas_recheck_outcome_type_2 != "not_found":
                    raise ValueError(
                        f"/components/schemas/RecheckOutcome_type_2 must match const 'not_found', got '{componentsschemas_recheck_outcome_type_2}'"
                    )
                return componentsschemas_recheck_outcome_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "not_established"):
                raise TypeError()
            componentsschemas_recheck_outcome_type_3 = cast(Literal["not_established"], data)
            if componentsschemas_recheck_outcome_type_3 != "not_established":
                raise ValueError(
                    f"/components/schemas/RecheckOutcome_type_3 must match const 'not_established', got '{componentsschemas_recheck_outcome_type_3}'"
                )
            return componentsschemas_recheck_outcome_type_3

        outcome = _parse_outcome(d.pop("outcome"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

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

        subject_id = UUID(d.pop("subject_id"))

        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_record(data: object) -> None | RecheckRecord | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                record_type_0 = RecheckRecord.from_dict(data)

                return record_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RecheckRecord | Unset, data)

        record = _parse_record(d.pop("record", UNSET))

        recheck_result = cls(
            commit_sha=commit_sha,
            outcome=outcome,
            started_at=started_at,
            subject=subject,
            subject_id=subject_id,
            reason=reason,
            record=record,
        )

        recheck_result.additional_properties = d
        return recheck_result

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
