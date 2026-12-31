from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.gcp_evidence_scope_type_0 import GcpEvidenceScopeType0
    from ..models.gcp_evidence_scope_type_1 import GcpEvidenceScopeType1
    from ..models.gcp_evidence_scope_type_2 import GcpEvidenceScopeType2
    from ..models.gcp_evidence_scope_type_3 import GcpEvidenceScopeType3
    from ..models.gcp_evidence_scope_type_4 import GcpEvidenceScopeType4
    from ..models.gcp_evidence_scope_type_5 import GcpEvidenceScopeType5
    from ..models.gcp_evidence_scope_type_6 import GcpEvidenceScopeType6
    from ..models.gcp_evidence_scope_type_7 import GcpEvidenceScopeType7


T = TypeVar("T", bound="CreateGcpEvidenceConnection")


@_attrs_define
class CreateGcpEvidenceConnection:
    """
    Attributes:
        environment_id (UUID):
        population (GcpEvidenceScopeType0 | GcpEvidenceScopeType1 | GcpEvidenceScopeType2 | GcpEvidenceScopeType3 |
            GcpEvidenceScopeType4 | GcpEvidenceScopeType5 | GcpEvidenceScopeType6 | GcpEvidenceScopeType7):
        project_id (str):
        project_number (str):
        service_account (None | str | Unset):
    """

    environment_id: UUID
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
    project_id: str
    project_number: str
    service_account: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.gcp_evidence_scope_type_0 import GcpEvidenceScopeType0  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_1 import GcpEvidenceScopeType1  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_2 import GcpEvidenceScopeType2  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_3 import GcpEvidenceScopeType3  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_4 import GcpEvidenceScopeType4  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_5 import GcpEvidenceScopeType5  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_6 import GcpEvidenceScopeType6  # noqa: PLC0415

        environment_id = str(self.environment_id)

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

        project_id = self.project_id

        project_number = self.project_number

        service_account: None | str | Unset
        if isinstance(self.service_account, Unset):
            service_account = UNSET
        else:
            service_account = self.service_account

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "environment_id": environment_id,
                "population": population,
                "project_id": project_id,
                "project_number": project_number,
            }
        )
        if service_account is not UNSET:
            field_dict["service_account"] = service_account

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
        environment_id = UUID(d.pop("environment_id"))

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

        project_id = d.pop("project_id")

        project_number = d.pop("project_number")

        def _parse_service_account(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_account = _parse_service_account(d.pop("service_account", UNSET))

        create_gcp_evidence_connection = cls(
            environment_id=environment_id,
            population=population,
            project_id=project_id,
            project_number=project_number,
            service_account=service_account,
        )

        return create_gcp_evidence_connection
