from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PopulationReport")


@_attrs_define
class PopulationReport:
    """One read of the approved population and what it found, for the operator.

    Attributes:
        outcome (Literal['DENIED'] | Literal['EMPTY'] | Literal['INCONCLUSIVE'] | Literal['OBSERVED'] |
            Literal['UNAVAILABLE']): What one read of the approved population found.

             Read only after every credited capability proved held, so a refusal here
             is not a missing grant: it is the API disabled on the project, a condition
             on the binding, or a coordinate Google does not know. Each is a settled
             answer the operator acts on, and each is spelled apart from "nothing
             there", which is the one state this enum exists to make visible.
        resource (str): What was read, e.g. `builds in us-central1 created since
             2026-09-01T00:00:00Z` or `service orbit-api in us-central1`.
    """

    outcome: (
        Literal["DENIED"]
        | Literal["EMPTY"]
        | Literal["INCONCLUSIVE"]
        | Literal["OBSERVED"]
        | Literal["UNAVAILABLE"]
    )
    resource: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        outcome: (
            Literal["DENIED"]
            | Literal["EMPTY"]
            | Literal["INCONCLUSIVE"]
            | Literal["OBSERVED"]
            | Literal["UNAVAILABLE"]
        )
        outcome = self.outcome

        resource = self.resource

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "outcome": outcome,
                "resource": resource,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_outcome(
            data: object,
        ) -> (
            Literal["DENIED"]
            | Literal["EMPTY"]
            | Literal["INCONCLUSIVE"]
            | Literal["OBSERVED"]
            | Literal["UNAVAILABLE"]
        ):
            try:
                if not (type(data) is str and data == "OBSERVED"):
                    raise TypeError()
                componentsschemas_population_type_0 = cast(Literal["OBSERVED"], data)
                if componentsschemas_population_type_0 != "OBSERVED":
                    raise ValueError(
                        f"/components/schemas/Population_type_0 must match const 'OBSERVED', got '{componentsschemas_population_type_0}'"
                    )
                return componentsschemas_population_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "EMPTY"):
                    raise TypeError()
                componentsschemas_population_type_1 = cast(Literal["EMPTY"], data)
                if componentsschemas_population_type_1 != "EMPTY":
                    raise ValueError(
                        f"/components/schemas/Population_type_1 must match const 'EMPTY', got '{componentsschemas_population_type_1}'"
                    )
                return componentsschemas_population_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DENIED"):
                    raise TypeError()
                componentsschemas_population_type_2 = cast(Literal["DENIED"], data)
                if componentsschemas_population_type_2 != "DENIED":
                    raise ValueError(
                        f"/components/schemas/Population_type_2 must match const 'DENIED', got '{componentsschemas_population_type_2}'"
                    )
                return componentsschemas_population_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNAVAILABLE"):
                    raise TypeError()
                componentsschemas_population_type_3 = cast(Literal["UNAVAILABLE"], data)
                if componentsschemas_population_type_3 != "UNAVAILABLE":
                    raise ValueError(
                        f"/components/schemas/Population_type_3 must match const 'UNAVAILABLE', got '{componentsschemas_population_type_3}'"
                    )
                return componentsschemas_population_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "INCONCLUSIVE"):
                raise TypeError()
            componentsschemas_population_type_4 = cast(Literal["INCONCLUSIVE"], data)
            if componentsschemas_population_type_4 != "INCONCLUSIVE":
                raise ValueError(
                    f"/components/schemas/Population_type_4 must match const 'INCONCLUSIVE', got '{componentsschemas_population_type_4}'"
                )
            return componentsschemas_population_type_4

        outcome = _parse_outcome(d.pop("outcome"))

        resource = d.pop("resource")

        population_report = cls(
            outcome=outcome,
            resource=resource,
        )

        population_report.additional_properties = d
        return population_report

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
