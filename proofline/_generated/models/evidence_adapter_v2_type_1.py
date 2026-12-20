from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gke_population_v2 import GkePopulationV2


T = TypeVar("T", bound="EvidenceAdapterV2Type1")


@_attrs_define
class EvidenceAdapterV2Type1:
    """
    Attributes:
        gcp_connection_id (UUID):
        id (UUID):
        kind (Literal['GCP_GKE_EXPLICIT']):
        population (GkePopulationV2):
    """

    gcp_connection_id: UUID
    id: UUID
    kind: Literal["GCP_GKE_EXPLICIT"]
    population: GkePopulationV2
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        gcp_connection_id = str(self.gcp_connection_id)

        id = str(self.id)

        kind = self.kind

        population = self.population.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "gcp_connection_id": gcp_connection_id,
                "id": id,
                "kind": kind,
                "population": population,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.gke_population_v2 import GkePopulationV2  # noqa: PLC0415

        d = dict(src_dict)
        gcp_connection_id = UUID(d.pop("gcp_connection_id"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["GCP_GKE_EXPLICIT"], d.pop("kind"))
        if kind != "GCP_GKE_EXPLICIT":
            raise ValueError(f"kind must match const 'GCP_GKE_EXPLICIT', got '{kind}'")

        population = GkePopulationV2.from_dict(d.pop("population"))

        evidence_adapter_v2_type_1 = cls(
            gcp_connection_id=gcp_connection_id,
            id=id,
            kind=kind,
            population=population,
        )

        evidence_adapter_v2_type_1.additional_properties = d
        return evidence_adapter_v2_type_1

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
