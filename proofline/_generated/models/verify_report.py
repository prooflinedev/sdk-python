from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.capability_report import CapabilityReport
    from ..models.population_report import PopulationReport


T = TypeVar("T", bound="VerifyReport")


@_attrs_define
class VerifyReport:
    """The full report of one verify pass.

    Attributes:
        capabilities (list[CapabilityReport]):
        connection_id (UUID):
        population (list[PopulationReport]): The population reads, in scope order. Empty when the pass did not read
             the population: a kind with no population read of its own (Artifact
             Registry, Pub/Sub, GKE), or a pass whose capability probe did not
             settle every grant, since a read under a missing grant proves nothing
             about presence.
        state (Literal['EMPTY'] | Literal['FAILING'] | Literal['PENDING'] | Literal['USABLE']): The settled verdict of
            one connection's verify pass: the typed outcome the
             route returns and `gcp_connections.verify_state` stores.
        detail (None | str | Unset): The condition the operator acts on, in server words: which capability
             was denied, what was empty, or why nothing settled. Server text, never
             markup.
    """

    capabilities: list[CapabilityReport]
    connection_id: UUID
    population: list[PopulationReport]
    state: Literal["EMPTY"] | Literal["FAILING"] | Literal["PENDING"] | Literal["USABLE"]
    detail: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capabilities = []
        for capabilities_item_data in self.capabilities:
            capabilities_item = capabilities_item_data.to_dict()
            capabilities.append(capabilities_item)

        connection_id = str(self.connection_id)

        population = []
        for population_item_data in self.population:
            population_item = population_item_data.to_dict()
            population.append(population_item)

        state: Literal["EMPTY"] | Literal["FAILING"] | Literal["PENDING"] | Literal["USABLE"]
        state = self.state

        detail: None | str | Unset
        if isinstance(self.detail, Unset):
            detail = UNSET
        else:
            detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "capabilities": capabilities,
                "connection_id": connection_id,
                "population": population,
                "state": state,
            }
        )
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.capability_report import CapabilityReport  # noqa: PLC0415
        from ..models.population_report import PopulationReport  # noqa: PLC0415

        d = dict(src_dict)
        capabilities = []
        _capabilities = d.pop("capabilities")
        for capabilities_item_data in _capabilities:
            capabilities_item = CapabilityReport.from_dict(capabilities_item_data)

            capabilities.append(capabilities_item)

        connection_id = UUID(d.pop("connection_id"))

        population = []
        _population = d.pop("population")
        for population_item_data in _population:
            population_item = PopulationReport.from_dict(population_item_data)

            population.append(population_item)

        def _parse_state(
            data: object,
        ) -> Literal["EMPTY"] | Literal["FAILING"] | Literal["PENDING"] | Literal["USABLE"]:
            try:
                if not (type(data) is str and data == "USABLE"):
                    raise TypeError()
                componentsschemas_verify_state_type_0 = cast(Literal["USABLE"], data)
                if componentsschemas_verify_state_type_0 != "USABLE":
                    raise ValueError(
                        f"/components/schemas/VerifyState_type_0 must match const 'USABLE', got '{componentsschemas_verify_state_type_0}'"
                    )
                return componentsschemas_verify_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PENDING"):
                    raise TypeError()
                componentsschemas_verify_state_type_1 = cast(Literal["PENDING"], data)
                if componentsschemas_verify_state_type_1 != "PENDING":
                    raise ValueError(
                        f"/components/schemas/VerifyState_type_1 must match const 'PENDING', got '{componentsschemas_verify_state_type_1}'"
                    )
                return componentsschemas_verify_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "FAILING"):
                    raise TypeError()
                componentsschemas_verify_state_type_2 = cast(Literal["FAILING"], data)
                if componentsschemas_verify_state_type_2 != "FAILING":
                    raise ValueError(
                        f"/components/schemas/VerifyState_type_2 must match const 'FAILING', got '{componentsschemas_verify_state_type_2}'"
                    )
                return componentsschemas_verify_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "EMPTY"):
                raise TypeError()
            componentsschemas_verify_state_type_3 = cast(Literal["EMPTY"], data)
            if componentsschemas_verify_state_type_3 != "EMPTY":
                raise ValueError(
                    f"/components/schemas/VerifyState_type_3 must match const 'EMPTY', got '{componentsschemas_verify_state_type_3}'"
                )
            return componentsschemas_verify_state_type_3

        state = _parse_state(d.pop("state"))

        def _parse_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        detail = _parse_detail(d.pop("detail", UNSET))

        verify_report = cls(
            capabilities=capabilities,
            connection_id=connection_id,
            population=population,
            state=state,
            detail=detail,
        )

        verify_report.additional_properties = d
        return verify_report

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
