from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.audit_status import AuditStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuditCadenceFiringView")


@_attrs_define
class AuditCadenceFiringView:
    """One firing: the head it captured, the whole-repository review it
    refreshed, and what came of it.

       Attributes:
           budget_credits (int):
           fired_at (datetime.datetime):
           head_pushed_at (datetime.datetime): When the push that recorded the head arrived; the firing's delay is
                `fired_at` less this.
           head_sha (str):
           id (UUID):
           outcome (Literal['CREATED'] | Literal['REFUSED']):
           refreshes_review_id (UUID): The earlier whole-repository review the refresh relates to.
           areas (int | None | Unset):
           audit_status (AuditStatus | None | Unset): The refresh's status, and once it ended, its coverage and when.
           audited_review_id (None | Unset | UUID): The whole-repository review of the chain that already reads the head,
                for `ALREADY_AUDITED`.
           complete_areas (int | None | Unset):
           detail (None | str | Unset):
           ended_at (datetime.datetime | None | Unset):
           reason (Literal['ALREADY_AUDITED'] | Literal['MONTHLY_LIMIT'] | Literal['NOT_ADMITTED'] |
               Literal['OVER_CEILING'] | Literal['SPEND_LIMIT'] | Literal['UNAUTHORIZED'] | Literal['UNFUNDED'] | None |
               Unset):
           review_id (None | Unset | UUID): The refresh it created.
    """

    budget_credits: int
    fired_at: datetime.datetime
    head_pushed_at: datetime.datetime
    head_sha: str
    id: UUID
    outcome: Literal["CREATED"] | Literal["REFUSED"]
    refreshes_review_id: UUID
    areas: int | None | Unset = UNSET
    audit_status: AuditStatus | None | Unset = UNSET
    audited_review_id: None | Unset | UUID = UNSET
    complete_areas: int | None | Unset = UNSET
    detail: None | str | Unset = UNSET
    ended_at: datetime.datetime | None | Unset = UNSET
    reason: (
        Literal["ALREADY_AUDITED"]
        | Literal["MONTHLY_LIMIT"]
        | Literal["NOT_ADMITTED"]
        | Literal["OVER_CEILING"]
        | Literal["SPEND_LIMIT"]
        | Literal["UNAUTHORIZED"]
        | Literal["UNFUNDED"]
        | None
        | Unset
    ) = UNSET
    review_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        budget_credits = self.budget_credits

        fired_at = self.fired_at.isoformat()

        head_pushed_at = self.head_pushed_at.isoformat()

        head_sha = self.head_sha

        id = str(self.id)

        outcome: Literal["CREATED"] | Literal["REFUSED"]
        outcome = self.outcome

        refreshes_review_id = str(self.refreshes_review_id)

        areas: int | None | Unset
        if isinstance(self.areas, Unset):
            areas = UNSET
        else:
            areas = self.areas

        audit_status: None | str | Unset
        if isinstance(self.audit_status, Unset):
            audit_status = UNSET
        elif isinstance(self.audit_status, AuditStatus):
            audit_status = self.audit_status.value
        else:
            audit_status = self.audit_status

        audited_review_id: None | str | Unset
        if isinstance(self.audited_review_id, Unset):
            audited_review_id = UNSET
        elif isinstance(self.audited_review_id, UUID):
            audited_review_id = str(self.audited_review_id)
        else:
            audited_review_id = self.audited_review_id

        complete_areas: int | None | Unset
        if isinstance(self.complete_areas, Unset):
            complete_areas = UNSET
        else:
            complete_areas = self.complete_areas

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        reason: (
            Literal["ALREADY_AUDITED"]
            | Literal["MONTHLY_LIMIT"]
            | Literal["NOT_ADMITTED"]
            | Literal["OVER_CEILING"]
            | Literal["SPEND_LIMIT"]
            | Literal["UNAUTHORIZED"]
            | Literal["UNFUNDED"]
            | None
            | Unset
        )
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason

        review_id: None | str | Unset
        if isinstance(self.review_id, Unset):
            review_id = UNSET
        elif isinstance(self.review_id, UUID):
            review_id = str(self.review_id)
        else:
            review_id = self.review_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "budget_credits": budget_credits,
                "fired_at": fired_at,
                "head_pushed_at": head_pushed_at,
                "head_sha": head_sha,
                "id": id,
                "outcome": outcome,
                "refreshes_review_id": refreshes_review_id,
            }
        )
        if areas is not UNSET:
            field_dict["areas"] = areas
        if audit_status is not UNSET:
            field_dict["audit_status"] = audit_status
        if audited_review_id is not UNSET:
            field_dict["audited_review_id"] = audited_review_id
        if complete_areas is not UNSET:
            field_dict["complete_areas"] = complete_areas
        if detail is not UNSET:
            field_dict["detail"] = detail
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if review_id is not UNSET:
            field_dict["review_id"] = review_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        budget_credits = d.pop("budget_credits")

        fired_at = datetime.datetime.fromisoformat(d.pop("fired_at"))

        head_pushed_at = datetime.datetime.fromisoformat(d.pop("head_pushed_at"))

        head_sha = d.pop("head_sha")

        id = UUID(d.pop("id"))

        def _parse_outcome(data: object) -> Literal["CREATED"] | Literal["REFUSED"]:
            try:
                if not (type(data) is str and data == "CREATED"):
                    raise TypeError()
                componentsschemas_audit_cadence_outcome_type_0 = cast(Literal["CREATED"], data)
                if componentsschemas_audit_cadence_outcome_type_0 != "CREATED":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceOutcome_type_0 must match const 'CREATED', got '{componentsschemas_audit_cadence_outcome_type_0}'"
                    )
                return componentsschemas_audit_cadence_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "REFUSED"):
                raise TypeError()
            componentsschemas_audit_cadence_outcome_type_1 = cast(Literal["REFUSED"], data)
            if componentsschemas_audit_cadence_outcome_type_1 != "REFUSED":
                raise ValueError(
                    f"/components/schemas/AuditCadenceOutcome_type_1 must match const 'REFUSED', got '{componentsschemas_audit_cadence_outcome_type_1}'"
                )
            return componentsschemas_audit_cadence_outcome_type_1

        outcome = _parse_outcome(d.pop("outcome"))

        refreshes_review_id = UUID(d.pop("refreshes_review_id"))

        def _parse_areas(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        areas = _parse_areas(d.pop("areas", UNSET))

        def _parse_audit_status(data: object) -> AuditStatus | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                audit_status_type_0 = AuditStatus(data)

                return audit_status_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AuditStatus | None | Unset, data)

        audit_status = _parse_audit_status(d.pop("audit_status", UNSET))

        def _parse_audited_review_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                audited_review_id_type_0 = UUID(data)

                return audited_review_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        audited_review_id = _parse_audited_review_id(d.pop("audited_review_id", UNSET))

        def _parse_complete_areas(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        complete_areas = _parse_complete_areas(d.pop("complete_areas", UNSET))

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)

                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("ended_at", UNSET))

        def _parse_reason(
            data: object,
        ) -> (
            Literal["ALREADY_AUDITED"]
            | Literal["MONTHLY_LIMIT"]
            | Literal["NOT_ADMITTED"]
            | Literal["OVER_CEILING"]
            | Literal["SPEND_LIMIT"]
            | Literal["UNAUTHORIZED"]
            | Literal["UNFUNDED"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "UNAUTHORIZED"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_0 = cast(Literal["UNAUTHORIZED"], data)
                if componentsschemas_audit_cadence_refusal_type_0 != "UNAUTHORIZED":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_0 must match const 'UNAUTHORIZED', got '{componentsschemas_audit_cadence_refusal_type_0}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MONTHLY_LIMIT"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_1 = cast(
                    Literal["MONTHLY_LIMIT"], data
                )
                if componentsschemas_audit_cadence_refusal_type_1 != "MONTHLY_LIMIT":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_1 must match const 'MONTHLY_LIMIT', got '{componentsschemas_audit_cadence_refusal_type_1}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNFUNDED"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_2 = cast(Literal["UNFUNDED"], data)
                if componentsschemas_audit_cadence_refusal_type_2 != "UNFUNDED":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_2 must match const 'UNFUNDED', got '{componentsschemas_audit_cadence_refusal_type_2}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SPEND_LIMIT"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_3 = cast(Literal["SPEND_LIMIT"], data)
                if componentsschemas_audit_cadence_refusal_type_3 != "SPEND_LIMIT":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_3 must match const 'SPEND_LIMIT', got '{componentsschemas_audit_cadence_refusal_type_3}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "OVER_CEILING"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_4 = cast(Literal["OVER_CEILING"], data)
                if componentsschemas_audit_cadence_refusal_type_4 != "OVER_CEILING":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_4 must match const 'OVER_CEILING', got '{componentsschemas_audit_cadence_refusal_type_4}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NOT_ADMITTED"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_5 = cast(Literal["NOT_ADMITTED"], data)
                if componentsschemas_audit_cadence_refusal_type_5 != "NOT_ADMITTED":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_5 must match const 'NOT_ADMITTED', got '{componentsschemas_audit_cadence_refusal_type_5}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ALREADY_AUDITED"):
                    raise TypeError()
                componentsschemas_audit_cadence_refusal_type_6 = cast(
                    Literal["ALREADY_AUDITED"], data
                )
                if componentsschemas_audit_cadence_refusal_type_6 != "ALREADY_AUDITED":
                    raise ValueError(
                        f"/components/schemas/AuditCadenceRefusal_type_6 must match const 'ALREADY_AUDITED', got '{componentsschemas_audit_cadence_refusal_type_6}'"
                    )
                return componentsschemas_audit_cadence_refusal_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["ALREADY_AUDITED"]
                | Literal["MONTHLY_LIMIT"]
                | Literal["NOT_ADMITTED"]
                | Literal["OVER_CEILING"]
                | Literal["SPEND_LIMIT"]
                | Literal["UNAUTHORIZED"]
                | Literal["UNFUNDED"]
                | None
                | Unset,
                data,
            )

        reason = _parse_reason(d.pop("reason", UNSET))

        def _parse_review_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_id_type_0 = UUID(data)

                return review_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        review_id = _parse_review_id(d.pop("review_id", UNSET))

        audit_cadence_firing_view = cls(
            budget_credits=budget_credits,
            fired_at=fired_at,
            head_pushed_at=head_pushed_at,
            head_sha=head_sha,
            id=id,
            outcome=outcome,
            refreshes_review_id=refreshes_review_id,
            areas=areas,
            audit_status=audit_status,
            audited_review_id=audited_review_id,
            complete_areas=complete_areas,
            detail=detail,
            ended_at=ended_at,
            reason=reason,
            review_id=review_id,
        )

        audit_cadence_firing_view.additional_properties = d
        return audit_cadence_firing_view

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
