from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gate_requirement_state import GateRequirementState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gate_requirement_latest_result import GateRequirementLatestResult
    from ..models.gate_requirement_origin_type_0 import GateRequirementOriginType0
    from ..models.gate_requirement_origin_type_1 import GateRequirementOriginType1
    from ..models.gate_requirement_origin_type_2 import GateRequirementOriginType2
    from ..models.gate_requirement_origin_type_3 import GateRequirementOriginType3
    from ..models.gate_requirement_person import GateRequirementPerson
    from ..models.gate_requirement_type_0 import GateRequirementType0
    from ..models.gate_requirement_type_1 import GateRequirementType1
    from ..models.gate_requirement_type_2 import GateRequirementType2
    from ..models.gate_requirement_type_3 import GateRequirementType3
    from ..models.gate_requirement_type_4 import GateRequirementType4
    from ..models.gate_requirement_type_5 import GateRequirementType5
    from ..models.gate_requirement_type_6 import GateRequirementType6
    from ..models.gate_requirement_type_7 import GateRequirementType7
    from ..models.gate_requirement_type_8 import GateRequirementType8
    from ..models.gate_requirement_type_9 import GateRequirementType9
    from ..models.gate_requirement_type_10 import GateRequirementType10


T = TypeVar("T", bound="GateRequirementEntry")


@_attrs_define
class GateRequirementEntry:
    """One entry at its current version.

    Attributes:
        entry_id (UUID): The entry's identity, its first row's id.
        origin (GateRequirementOriginType0 | GateRequirementOriginType1 | GateRequirementOriginType2 |
            GateRequirementOriginType3): What proposed an entry.
        proposed_at (datetime.datetime):
        requirement (GateRequirementType0 | GateRequirementType1 | GateRequirementType10 | GateRequirementType2 |
            GateRequirementType3 | GateRequirementType4 | GateRequirementType5 | GateRequirementType6 | GateRequirementType7
            | GateRequirementType8 | GateRequirementType9): One requirement in a change-check family's input form.
        state (GateRequirementState): Where an entry stands: only `CONFIRMED` is a premise a gate may count.
        updated_at (datetime.datetime):
        version_id (UUID): The current version's row id.
        acted_by (GateRequirementPerson | None | Unset): The person who confirmed or withdrew the entry, or added it.
            `None`
             for a proposal no person has acted on.
        latest_result (GateRequirementLatestResult | None | Unset): What the newest `KIAN` pull-request environment
            assessment that asked
             a confirmed entry's current version recorded for it, or the newest
             delivered re-check of such an assessment that asked it again, whichever
             is newer. `None` for any other entry and before any assessment asked it.
             A `NOT_ESTABLISHED` result makes the entry unchecked, a setup task.
        purpose (None | str | Unset): Why the cited code needs the requirement, in one sentence, where its
             lines show it. Present only with `summary`.
        service (None | str | Unset): The one service the target binds that a gate asks the requirement
             of, by its ECS or Cloud Run service name. `None` asks it of every
             service the target binds.
        summary (None | str | Unset): What the requirement asks for in plain words, as the derivation's
             model read it from the cited lines. Display text only: `requirement`
             defines the check. `None` for an entry a person added and for a
             proposal recorded without one.
    """

    entry_id: UUID
    origin: (
        GateRequirementOriginType0
        | GateRequirementOriginType1
        | GateRequirementOriginType2
        | GateRequirementOriginType3
    )
    proposed_at: datetime.datetime
    requirement: (
        GateRequirementType0
        | GateRequirementType1
        | GateRequirementType10
        | GateRequirementType2
        | GateRequirementType3
        | GateRequirementType4
        | GateRequirementType5
        | GateRequirementType6
        | GateRequirementType7
        | GateRequirementType8
        | GateRequirementType9
    )
    state: GateRequirementState
    updated_at: datetime.datetime
    version_id: UUID
    acted_by: GateRequirementPerson | None | Unset = UNSET
    latest_result: GateRequirementLatestResult | None | Unset = UNSET
    purpose: None | str | Unset = UNSET
    service: None | str | Unset = UNSET
    summary: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gate_requirement_latest_result import GateRequirementLatestResult  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_0 import GateRequirementOriginType0  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_1 import GateRequirementOriginType1  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_2 import GateRequirementOriginType2  # noqa: PLC0415
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415
        from ..models.gate_requirement_type_0 import GateRequirementType0  # noqa: PLC0415
        from ..models.gate_requirement_type_1 import GateRequirementType1  # noqa: PLC0415
        from ..models.gate_requirement_type_2 import GateRequirementType2  # noqa: PLC0415
        from ..models.gate_requirement_type_3 import GateRequirementType3  # noqa: PLC0415
        from ..models.gate_requirement_type_4 import GateRequirementType4  # noqa: PLC0415
        from ..models.gate_requirement_type_5 import GateRequirementType5  # noqa: PLC0415
        from ..models.gate_requirement_type_6 import GateRequirementType6  # noqa: PLC0415
        from ..models.gate_requirement_type_7 import GateRequirementType7  # noqa: PLC0415
        from ..models.gate_requirement_type_8 import GateRequirementType8  # noqa: PLC0415
        from ..models.gate_requirement_type_9 import GateRequirementType9  # noqa: PLC0415

        entry_id = str(self.entry_id)

        origin: dict[str, Any]
        if isinstance(self.origin, GateRequirementOriginType0):
            origin = self.origin.to_dict()
        elif isinstance(self.origin, GateRequirementOriginType1):
            origin = self.origin.to_dict()
        elif isinstance(self.origin, GateRequirementOriginType2):
            origin = self.origin.to_dict()
        else:
            origin = self.origin.to_dict()

        proposed_at = self.proposed_at.isoformat()

        requirement: dict[str, Any]
        if isinstance(self.requirement, GateRequirementType0):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType1):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType2):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType3):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType4):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType5):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType6):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType7):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType8):
            requirement = self.requirement.to_dict()
        elif isinstance(self.requirement, GateRequirementType9):
            requirement = self.requirement.to_dict()
        else:
            requirement = self.requirement.to_dict()

        state = self.state.value

        updated_at = self.updated_at.isoformat()

        version_id = str(self.version_id)

        acted_by: dict[str, Any] | None | Unset
        if isinstance(self.acted_by, Unset):
            acted_by = UNSET
        elif isinstance(self.acted_by, GateRequirementPerson):
            acted_by = self.acted_by.to_dict()
        else:
            acted_by = self.acted_by

        latest_result: dict[str, Any] | None | Unset
        if isinstance(self.latest_result, Unset):
            latest_result = UNSET
        elif isinstance(self.latest_result, GateRequirementLatestResult):
            latest_result = self.latest_result.to_dict()
        else:
            latest_result = self.latest_result

        purpose: None | str | Unset
        if isinstance(self.purpose, Unset):
            purpose = UNSET
        else:
            purpose = self.purpose

        service: None | str | Unset
        if isinstance(self.service, Unset):
            service = UNSET
        else:
            service = self.service

        summary: None | str | Unset
        if isinstance(self.summary, Unset):
            summary = UNSET
        else:
            summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entry_id": entry_id,
                "origin": origin,
                "proposed_at": proposed_at,
                "requirement": requirement,
                "state": state,
                "updated_at": updated_at,
                "version_id": version_id,
            }
        )
        if acted_by is not UNSET:
            field_dict["acted_by"] = acted_by
        if latest_result is not UNSET:
            field_dict["latest_result"] = latest_result
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if service is not UNSET:
            field_dict["service"] = service
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gate_requirement_latest_result import GateRequirementLatestResult  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_0 import GateRequirementOriginType0  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_1 import GateRequirementOriginType1  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_2 import GateRequirementOriginType2  # noqa: PLC0415
        from ..models.gate_requirement_origin_type_3 import GateRequirementOriginType3  # noqa: PLC0415
        from ..models.gate_requirement_person import GateRequirementPerson  # noqa: PLC0415
        from ..models.gate_requirement_type_0 import GateRequirementType0  # noqa: PLC0415
        from ..models.gate_requirement_type_1 import GateRequirementType1  # noqa: PLC0415
        from ..models.gate_requirement_type_2 import GateRequirementType2  # noqa: PLC0415
        from ..models.gate_requirement_type_3 import GateRequirementType3  # noqa: PLC0415
        from ..models.gate_requirement_type_4 import GateRequirementType4  # noqa: PLC0415
        from ..models.gate_requirement_type_5 import GateRequirementType5  # noqa: PLC0415
        from ..models.gate_requirement_type_6 import GateRequirementType6  # noqa: PLC0415
        from ..models.gate_requirement_type_7 import GateRequirementType7  # noqa: PLC0415
        from ..models.gate_requirement_type_8 import GateRequirementType8  # noqa: PLC0415
        from ..models.gate_requirement_type_9 import GateRequirementType9  # noqa: PLC0415
        from ..models.gate_requirement_type_10 import GateRequirementType10  # noqa: PLC0415

        d = dict(src_dict)
        entry_id = UUID(d.pop("entry_id"))

        def _parse_origin(
            data: object,
        ) -> (
            GateRequirementOriginType0
            | GateRequirementOriginType1
            | GateRequirementOriginType2
            | GateRequirementOriginType3
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_origin_type_0 = (
                    GateRequirementOriginType0.from_dict(data)
                )

                return componentsschemas_gate_requirement_origin_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_origin_type_1 = (
                    GateRequirementOriginType1.from_dict(data)
                )

                return componentsschemas_gate_requirement_origin_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_origin_type_2 = (
                    GateRequirementOriginType2.from_dict(data)
                )

                return componentsschemas_gate_requirement_origin_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_gate_requirement_origin_type_3 = GateRequirementOriginType3.from_dict(
                data
            )

            return componentsschemas_gate_requirement_origin_type_3

        origin = _parse_origin(d.pop("origin"))

        proposed_at = datetime.datetime.fromisoformat(d.pop("proposed_at"))

        def _parse_requirement(
            data: object,
        ) -> (
            GateRequirementType0
            | GateRequirementType1
            | GateRequirementType10
            | GateRequirementType2
            | GateRequirementType3
            | GateRequirementType4
            | GateRequirementType5
            | GateRequirementType6
            | GateRequirementType7
            | GateRequirementType8
            | GateRequirementType9
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_0 = GateRequirementType0.from_dict(data)

                return componentsschemas_gate_requirement_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_1 = GateRequirementType1.from_dict(data)

                return componentsschemas_gate_requirement_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_2 = GateRequirementType2.from_dict(data)

                return componentsschemas_gate_requirement_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_3 = GateRequirementType3.from_dict(data)

                return componentsschemas_gate_requirement_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_4 = GateRequirementType4.from_dict(data)

                return componentsschemas_gate_requirement_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_5 = GateRequirementType5.from_dict(data)

                return componentsschemas_gate_requirement_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_6 = GateRequirementType6.from_dict(data)

                return componentsschemas_gate_requirement_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_7 = GateRequirementType7.from_dict(data)

                return componentsschemas_gate_requirement_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_8 = GateRequirementType8.from_dict(data)

                return componentsschemas_gate_requirement_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gate_requirement_type_9 = GateRequirementType9.from_dict(data)

                return componentsschemas_gate_requirement_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_gate_requirement_type_10 = GateRequirementType10.from_dict(data)

            return componentsschemas_gate_requirement_type_10

        requirement = _parse_requirement(d.pop("requirement"))

        state = GateRequirementState(d.pop("state"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        version_id = UUID(d.pop("version_id"))

        def _parse_acted_by(data: object) -> GateRequirementPerson | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                acted_by_type_0 = GateRequirementPerson.from_dict(data)

                return acted_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateRequirementPerson | None | Unset, data)

        acted_by = _parse_acted_by(d.pop("acted_by", UNSET))

        def _parse_latest_result(data: object) -> GateRequirementLatestResult | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_result_type_0 = GateRequirementLatestResult.from_dict(data)

                return latest_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateRequirementLatestResult | None | Unset, data)

        latest_result = _parse_latest_result(d.pop("latest_result", UNSET))

        def _parse_purpose(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purpose = _parse_purpose(d.pop("purpose", UNSET))

        def _parse_service(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service = _parse_service(d.pop("service", UNSET))

        def _parse_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        summary = _parse_summary(d.pop("summary", UNSET))

        gate_requirement_entry = cls(
            entry_id=entry_id,
            origin=origin,
            proposed_at=proposed_at,
            requirement=requirement,
            state=state,
            updated_at=updated_at,
            version_id=version_id,
            acted_by=acted_by,
            latest_result=latest_result,
            purpose=purpose,
            service=service,
            summary=summary,
        )

        gate_requirement_entry.additional_properties = d
        return gate_requirement_entry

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
