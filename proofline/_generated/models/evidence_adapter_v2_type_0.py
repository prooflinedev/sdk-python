from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.gcp_evidence_scope_type_0 import GcpEvidenceScopeType0
    from ..models.gcp_evidence_scope_type_1 import GcpEvidenceScopeType1
    from ..models.gcp_evidence_scope_type_2 import GcpEvidenceScopeType2
    from ..models.gcp_evidence_scope_type_3 import GcpEvidenceScopeType3
    from ..models.gcp_evidence_scope_type_4 import GcpEvidenceScopeType4
    from ..models.gcp_evidence_scope_type_5 import GcpEvidenceScopeType5
    from ..models.gcp_evidence_scope_type_6 import GcpEvidenceScopeType6
    from ..models.gcp_evidence_scope_type_7 import GcpEvidenceScopeType7


T = TypeVar("T", bound="EvidenceAdapterV2Type0")


@_attrs_define
class EvidenceAdapterV2Type0:
    """
    Attributes:
        gcp_connection_id (UUID):
        id (UUID):
        kind (Literal['GCP_EVIDENCE_EXPLICIT']):
        population (GcpEvidenceScopeType0 | GcpEvidenceScopeType1 | GcpEvidenceScopeType2 | GcpEvidenceScopeType3 |
            GcpEvidenceScopeType4 | GcpEvidenceScopeType5 | GcpEvidenceScopeType6 | GcpEvidenceScopeType7):
    """

    gcp_connection_id: UUID
    id: UUID
    kind: Literal["GCP_EVIDENCE_EXPLICIT"]
    population: (
        GcpEvidenceScopeType0
        | GcpEvidenceScopeType1
        | GcpEvidenceScopeType2
        | GcpEvidenceScopeType3
        | GcpEvidenceScopeType4
        | GcpEvidenceScopeType5
        | GcpEvidenceScopeType6
        | GcpEvidenceScopeType7
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gcp_evidence_scope_type_0 import GcpEvidenceScopeType0  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_1 import GcpEvidenceScopeType1  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_2 import GcpEvidenceScopeType2  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_3 import GcpEvidenceScopeType3  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_4 import GcpEvidenceScopeType4  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_5 import GcpEvidenceScopeType5  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_6 import GcpEvidenceScopeType6  # noqa: PLC0415

        gcp_connection_id = str(self.gcp_connection_id)

        id = str(self.id)

        kind = self.kind

        population: dict[str, Any]
        if isinstance(self.population, GcpEvidenceScopeType0):
            population = self.population.to_dict()
        elif isinstance(self.population, GcpEvidenceScopeType1):
            population = self.population.to_dict()
        elif isinstance(self.population, GcpEvidenceScopeType2):
            population = self.population.to_dict()
        elif isinstance(self.population, GcpEvidenceScopeType3):
            population = self.population.to_dict()
        elif isinstance(self.population, GcpEvidenceScopeType4):
            population = self.population.to_dict()
        elif isinstance(self.population, GcpEvidenceScopeType5):
            population = self.population.to_dict()
        elif isinstance(self.population, GcpEvidenceScopeType6):
            population = self.population.to_dict()
        else:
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
        from ..models.gcp_evidence_scope_type_0 import GcpEvidenceScopeType0  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_1 import GcpEvidenceScopeType1  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_2 import GcpEvidenceScopeType2  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_3 import GcpEvidenceScopeType3  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_4 import GcpEvidenceScopeType4  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_5 import GcpEvidenceScopeType5  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_6 import GcpEvidenceScopeType6  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_7 import GcpEvidenceScopeType7  # noqa: PLC0415

        d = dict(src_dict)
        gcp_connection_id = UUID(d.pop("gcp_connection_id"))

        id = UUID(d.pop("id"))

        kind = cast(Literal["GCP_EVIDENCE_EXPLICIT"], d.pop("kind"))
        if kind != "GCP_EVIDENCE_EXPLICIT":
            raise ValueError(f"kind must match const 'GCP_EVIDENCE_EXPLICIT', got '{kind}'")

        def _parse_population(
            data: object,
        ) -> (
            GcpEvidenceScopeType0
            | GcpEvidenceScopeType1
            | GcpEvidenceScopeType2
            | GcpEvidenceScopeType3
            | GcpEvidenceScopeType4
            | GcpEvidenceScopeType5
            | GcpEvidenceScopeType6
            | GcpEvidenceScopeType7
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_0 = GcpEvidenceScopeType0.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_1 = GcpEvidenceScopeType1.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_2 = GcpEvidenceScopeType2.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_3 = GcpEvidenceScopeType3.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_4 = GcpEvidenceScopeType4.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_5 = GcpEvidenceScopeType5.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_gcp_evidence_scope_type_6 = GcpEvidenceScopeType6.from_dict(data)

                return componentsschemas_gcp_evidence_scope_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_gcp_evidence_scope_type_7 = GcpEvidenceScopeType7.from_dict(data)

            return componentsschemas_gcp_evidence_scope_type_7

        population = _parse_population(d.pop("population"))

        evidence_adapter_v2_type_0 = cls(
            gcp_connection_id=gcp_connection_id,
            id=id,
            kind=kind,
            population=population,
        )

        evidence_adapter_v2_type_0.additional_properties = d
        return evidence_adapter_v2_type_0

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
