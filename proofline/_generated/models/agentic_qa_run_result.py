from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agentic_qa_run_phase_type_0 import AgenticQaRunPhaseType0
from ..models.agentic_qa_run_trigger import AgenticQaRunTrigger
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agentic_qa_run_credits import AgenticQaRunCredits


T = TypeVar("T", bound="AgenticQaRunResult")


@_attrs_define
class AgenticQaRunResult:
    """
    Attributes:
        created_at (datetime.datetime):
        credits_ (AgenticQaRunCredits): What a run's allocation holds and has charged, in microcredits.
        id (UUID):
        incomplete (list[str]):
        phase (AgenticQaRunPhaseType0 | Literal['QUEUED'] | Literal['RUNNING'] | Literal['SETTLING']): Where a run is in
            its life.
        setup_id (UUID):
        setup_revision (int):
        trigger (AgenticQaRunTrigger): How a run was started.
        coverage (None | str | Unset):
        end (None | str | Unset):
        ended_at (datetime.datetime | None | Unset):
    """

    created_at: datetime.datetime
    credits_: AgenticQaRunCredits
    id: UUID
    incomplete: list[str]
    phase: AgenticQaRunPhaseType0 | Literal["QUEUED"] | Literal["RUNNING"] | Literal["SETTLING"]
    setup_id: UUID
    setup_revision: int
    trigger: AgenticQaRunTrigger
    coverage: None | str | Unset = UNSET
    end: None | str | Unset = UNSET
    ended_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at.isoformat()

        credits_ = self.credits_.to_dict()

        id = str(self.id)

        incomplete = self.incomplete

        phase: Literal["QUEUED"] | Literal["RUNNING"] | Literal["SETTLING"] | str
        if isinstance(self.phase, AgenticQaRunPhaseType0):
            phase = self.phase.value
        else:
            phase = self.phase

        setup_id = str(self.setup_id)

        setup_revision = self.setup_revision

        trigger = self.trigger.value

        coverage: None | str | Unset
        if isinstance(self.coverage, Unset):
            coverage = UNSET
        else:
            coverage = self.coverage

        end: None | str | Unset
        if isinstance(self.end, Unset):
            end = UNSET
        else:
            end = self.end

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "created_at": created_at,
                "credits": credits_,
                "id": id,
                "incomplete": incomplete,
                "phase": phase,
                "setup_id": setup_id,
                "setup_revision": setup_revision,
                "trigger": trigger,
            }
        )
        if coverage is not UNSET:
            field_dict["coverage"] = coverage
        if end is not UNSET:
            field_dict["end"] = end
        if ended_at is not UNSET:
            field_dict["ended_at"] = ended_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agentic_qa_run_credits import AgenticQaRunCredits  # noqa: PLC0415

        d = dict(src_dict)
        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        credits_ = AgenticQaRunCredits.from_dict(d.pop("credits"))

        id = UUID(d.pop("id"))

        incomplete = cast(list[str], d.pop("incomplete"))

        def _parse_phase(
            data: object,
        ) -> AgenticQaRunPhaseType0 | Literal["QUEUED"] | Literal["RUNNING"] | Literal["SETTLING"]:
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_agentic_qa_run_phase_type_0 = AgenticQaRunPhaseType0(data)

                return componentsschemas_agentic_qa_run_phase_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "QUEUED"):
                    raise TypeError()
                componentsschemas_agentic_qa_run_phase_type_1 = cast(Literal["QUEUED"], data)
                if componentsschemas_agentic_qa_run_phase_type_1 != "QUEUED":
                    raise ValueError(
                        f"/components/schemas/AgenticQaRunPhase_type_1 must match const 'QUEUED', got '{componentsschemas_agentic_qa_run_phase_type_1}'"
                    )
                return componentsschemas_agentic_qa_run_phase_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "RUNNING"):
                    raise TypeError()
                componentsschemas_agentic_qa_run_phase_type_2 = cast(Literal["RUNNING"], data)
                if componentsschemas_agentic_qa_run_phase_type_2 != "RUNNING":
                    raise ValueError(
                        f"/components/schemas/AgenticQaRunPhase_type_2 must match const 'RUNNING', got '{componentsschemas_agentic_qa_run_phase_type_2}'"
                    )
                return componentsschemas_agentic_qa_run_phase_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SETTLING"):
                raise TypeError()
            componentsschemas_agentic_qa_run_phase_type_3 = cast(Literal["SETTLING"], data)
            if componentsschemas_agentic_qa_run_phase_type_3 != "SETTLING":
                raise ValueError(
                    f"/components/schemas/AgenticQaRunPhase_type_3 must match const 'SETTLING', got '{componentsschemas_agentic_qa_run_phase_type_3}'"
                )
            return componentsschemas_agentic_qa_run_phase_type_3

        phase = _parse_phase(d.pop("phase"))

        setup_id = UUID(d.pop("setup_id"))

        setup_revision = d.pop("setup_revision")

        trigger = AgenticQaRunTrigger(d.pop("trigger"))

        def _parse_coverage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        coverage = _parse_coverage(d.pop("coverage", UNSET))

        def _parse_end(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        end = _parse_end(d.pop("end", UNSET))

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

        agentic_qa_run_result = cls(
            created_at=created_at,
            credits_=credits_,
            id=id,
            incomplete=incomplete,
            phase=phase,
            setup_id=setup_id,
            setup_revision=setup_revision,
            trigger=trigger,
            coverage=coverage,
            end=end,
            ended_at=ended_at,
        )

        agentic_qa_run_result.additional_properties = d
        return agentic_qa_run_result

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
