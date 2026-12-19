from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.gate_requirement_result import GateRequirementResult
from ..types import UNSET, Unset

T = TypeVar("T", bound="GateRequirementDecidingService")


@_attrs_define
class GateRequirementDecidingService:
    """A service whose judgement decided a latest result, with the Cloud Run
    revision and its share of the service's traffic where Kian judged one.

       Attributes:
           result (GateRequirementResult): What an assessment found for a confirmed entry.
           service (str):
           revision (None | str | Unset):
           traffic_percent (int | None | Unset): The share of the service's traffic the revision served, in percent.
    """

    result: GateRequirementResult
    service: str
    revision: None | str | Unset = UNSET
    traffic_percent: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        result = self.result.value

        service = self.service

        revision: None | str | Unset
        if isinstance(self.revision, Unset):
            revision = UNSET
        else:
            revision = self.revision

        traffic_percent: int | None | Unset
        if isinstance(self.traffic_percent, Unset):
            traffic_percent = UNSET
        else:
            traffic_percent = self.traffic_percent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "result": result,
                "service": service,
            }
        )
        if revision is not UNSET:
            field_dict["revision"] = revision
        if traffic_percent is not UNSET:
            field_dict["traffic_percent"] = traffic_percent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        result = GateRequirementResult(d.pop("result"))

        service = d.pop("service")

        def _parse_revision(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        revision = _parse_revision(d.pop("revision", UNSET))

        def _parse_traffic_percent(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        traffic_percent = _parse_traffic_percent(d.pop("traffic_percent", UNSET))

        gate_requirement_deciding_service = cls(
            result=result,
            service=service,
            revision=revision,
            traffic_percent=traffic_percent,
        )

        gate_requirement_deciding_service.additional_properties = d
        return gate_requirement_deciding_service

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
