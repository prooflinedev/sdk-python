from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agentic_qa_verdict import AgenticQaVerdict


T = TypeVar("T", bound="AgenticQaObservationResult")


@_attrs_define
class AgenticQaObservationResult:
    """
    Attributes:
        observed_at (datetime.datetime):
        run_id (UUID):
        verdict (AgenticQaVerdict | None | Unset):
    """

    observed_at: datetime.datetime
    run_id: UUID
    verdict: AgenticQaVerdict | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agentic_qa_verdict import AgenticQaVerdict  # noqa: PLC0415

        observed_at = self.observed_at.isoformat()

        run_id = str(self.run_id)

        verdict: dict[str, Any] | None | Unset
        if isinstance(self.verdict, Unset):
            verdict = UNSET
        elif isinstance(self.verdict, AgenticQaVerdict):
            verdict = self.verdict.to_dict()
        else:
            verdict = self.verdict

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "observed_at": observed_at,
                "run_id": run_id,
            }
        )
        if verdict is not UNSET:
            field_dict["verdict"] = verdict

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agentic_qa_verdict import AgenticQaVerdict  # noqa: PLC0415

        d = dict(src_dict)
        observed_at = datetime.datetime.fromisoformat(d.pop("observed_at"))

        run_id = UUID(d.pop("run_id"))

        def _parse_verdict(data: object) -> AgenticQaVerdict | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                verdict_type_0 = AgenticQaVerdict.from_dict(data)

                return verdict_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgenticQaVerdict | None | Unset, data)

        verdict = _parse_verdict(d.pop("verdict", UNSET))

        agentic_qa_observation_result = cls(
            observed_at=observed_at,
            run_id=run_id,
            verdict=verdict,
        )

        agentic_qa_observation_result.additional_properties = d
        return agentic_qa_observation_result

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
