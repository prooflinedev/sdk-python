from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gate_requirement_exception_end import GateRequirementExceptionEnd
    from ..models.gate_requirement_person import GateRequirementPerson


T = TypeVar("T", bound="GateRequirementException")


@_attrs_define
class GateRequirementException:
    """One exception as the target's page lists it.

    Attributes:
        entry_id (UUID): The entry it lets pass.
        granted_at (datetime.datetime):
        granted_by (GateRequirementPerson): A Proofline user, by stable id; the login and name are display metadata.
        id (UUID):
        reason (str): Why the person let the entry pass, in their words.
        scope (Literal['COMMIT'] | Literal['DATED']): How far an exception reaches.
        commit_sha (None | str | Unset): The commit a `COMMIT` exception covers.
        ended (GateRequirementExceptionEnd | None | Unset): The person's end of the exception before it ended on its
            own. An ended
             exception has no effect on later decisions.
        ends_at (datetime.datetime | None | Unset): When a `DATED` exception ends.
        used_at (datetime.datetime | None | Unset): When a gate decision used a `COMMIT` exception. A used exception has
             no further effect.
    """

    entry_id: UUID
    granted_at: datetime.datetime
    granted_by: GateRequirementPerson
    id: UUID
    reason: str
    scope: Literal["COMMIT"] | Literal["DATED"]
    commit_sha: None | str | Unset = UNSET
    ended: GateRequirementExceptionEnd | None | Unset = UNSET
    ends_at: datetime.datetime | None | Unset = UNSET
    used_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_requirement_exception_end import GateRequirementExceptionEnd  # noqa: PLC0415

        entry_id = str(self.entry_id)

        granted_at = self.granted_at.isoformat()

        granted_by = self.granted_by.to_dict()

        id = str(self.id)

        reason = self.reason

        scope: Literal["COMMIT"] | Literal["DATED"]
        scope = self.scope

        commit_sha: None | str | Unset
        if isinstance(self.commit_sha, Unset):
            commit_sha = UNSET
        else:
            commit_sha = self.commit_sha

        ended: dict[str, Any] | None | Unset
        if isinstance(self.ended, Unset):
            ended = UNSET
        elif isinstance(self.ended, GateRequirementExceptionEnd):
            ended = self.ended.to_dict()
        else:
            ended = self.ended

        ends_at: None | str | Unset
        if isinstance(self.ends_at, Unset):
            ends_at = UNSET
        elif isinstance(self.ends_at, datetime.datetime):
            ends_at = self.ends_at.isoformat()
        else:
            ends_at = self.ends_at

        used_at: None | str | Unset
        if isinstance(self.used_at, Unset):
            used_at = UNSET
        elif isinstance(self.used_at, datetime.datetime):
            used_at = self.used_at.isoformat()
        else:
            used_at = self.used_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entry_id": entry_id,
                "granted_at": granted_at,
                "granted_by": granted_by,
                "id": id,
                "reason": reason,
                "scope": scope,
            }
        )
        if commit_sha is not UNSET:
            field_dict["commit_sha"] = commit_sha
        if ended is not UNSET:
            field_dict["ended"] = ended
        if ends_at is not UNSET:
            field_dict["ends_at"] = ends_at
        if used_at is not UNSET:
            field_dict["used_at"] = used_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_exception_end import GateRequirementExceptionEnd  # noqa: PLC0415
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415

        d = dict(src_dict)
        entry_id = UUID(d.pop("entry_id"))

        granted_at = datetime.datetime.fromisoformat(d.pop("granted_at"))

        granted_by = GateRequirementPerson.from_dict(d.pop("granted_by"))

        id = UUID(d.pop("id"))

        reason = d.pop("reason")

        def _parse_scope(data: object) -> Literal["COMMIT"] | Literal["DATED"]:
            try:
                if not (type(data) is str and data == "COMMIT"):
                    raise TypeError()
                componentsschemas_gate_requirement_exception_scope_type_0 = cast(
                    Literal["COMMIT"], data
                )
                if componentsschemas_gate_requirement_exception_scope_type_0 != "COMMIT":
                    raise ValueError(
                        f"/components/schemas/GateRequirementExceptionScope_type_0 must match const 'COMMIT', got '{componentsschemas_gate_requirement_exception_scope_type_0}'"
                    )
                return componentsschemas_gate_requirement_exception_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "DATED"):
                raise TypeError()
            componentsschemas_gate_requirement_exception_scope_type_1 = cast(Literal["DATED"], data)
            if componentsschemas_gate_requirement_exception_scope_type_1 != "DATED":
                raise ValueError(
                    f"/components/schemas/GateRequirementExceptionScope_type_1 must match const 'DATED', got '{componentsschemas_gate_requirement_exception_scope_type_1}'"
                )
            return componentsschemas_gate_requirement_exception_scope_type_1

        scope = _parse_scope(d.pop("scope"))

        def _parse_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        commit_sha = _parse_commit_sha(d.pop("commit_sha", UNSET))

        def _parse_ended(data: object) -> GateRequirementExceptionEnd | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                ended_type_0 = GateRequirementExceptionEnd.from_dict(data)

                return ended_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateRequirementExceptionEnd | None | Unset, data)

        ended = _parse_ended(d.pop("ended", UNSET))

        def _parse_ends_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ends_at_type_0 = datetime.datetime.fromisoformat(data)

                return ends_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ends_at = _parse_ends_at(d.pop("ends_at", UNSET))

        def _parse_used_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                used_at_type_0 = datetime.datetime.fromisoformat(data)

                return used_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        used_at = _parse_used_at(d.pop("used_at", UNSET))

        gate_requirement_exception = cls(
            entry_id=entry_id,
            granted_at=granted_at,
            granted_by=granted_by,
            id=id,
            reason=reason,
            scope=scope,
            commit_sha=commit_sha,
            ended=ended,
            ends_at=ends_at,
            used_at=used_at,
        )

        gate_requirement_exception.additional_properties = d
        return gate_requirement_exception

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
