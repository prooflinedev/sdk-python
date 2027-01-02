from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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


T = TypeVar("T", bound="GcpEvidenceConnection")


@_attrs_define
class GcpEvidenceConnection:
    """
    Attributes:
        bound (bool):
        environment_id (UUID):
        id (UUID):
        permission_manifest_version (str):
        population (GcpEvidenceScopeType0 | GcpEvidenceScopeType1 | GcpEvidenceScopeType2 | GcpEvidenceScopeType3 |
            GcpEvidenceScopeType4 | GcpEvidenceScopeType5 | GcpEvidenceScopeType6 | GcpEvidenceScopeType7):
        project_id (str):
        project_number (str):
        service_account (str):
        trusted_google_principals (list[str]): Deployment-owned Google service accounts, when this connection was
             migrated to reaching Google Cloud as Proofline itself rather than by
             federating an AWS identity. Empty on a connection that
             still federates. Public trust configuration, never a credential.
        workload_identity_audience (str):
        revoked_at (datetime.datetime | None | Unset):
        trusted_aws_principal (None | str | Unset):
        unused_acknowledged_at (datetime.datetime | None | Unset): When an administrator recorded that the project does
            not deploy through
             this product, for a source whose population is empty. `None`
             on every other source: the verify pass clears the acknowledgement
             whenever it settles on a verdict other than `EMPTY`.
        verify_detail (None | str | Unset): The condition the operator acts on, in the verify pass's own words.
        verify_state (Literal['EMPTY'] | Literal['FAILING'] | Literal['PENDING'] | Literal['USABLE'] | None | Unset):
            The settled verdict of the connection's last verify pass,
             or `None` for a connection never verified. `EMPTY` is the one
             the environment page has to show: every read granted and nothing
             there to read.
    """

    bound: bool
    environment_id: UUID
    id: UUID
    permission_manifest_version: str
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
    service_account: str
    trusted_google_principals: list[str]
    workload_identity_audience: str
    revoked_at: datetime.datetime | None | Unset = UNSET
    trusted_aws_principal: None | str | Unset = UNSET
    unused_acknowledged_at: datetime.datetime | None | Unset = UNSET
    verify_detail: None | str | Unset = UNSET
    verify_state: (
        Literal["EMPTY"]
        | Literal["FAILING"]
        | Literal["PENDING"]
        | Literal["USABLE"]
        | None
        | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.gcp_evidence_scope_type_0 import GcpEvidenceScopeType0  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_1 import GcpEvidenceScopeType1  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_2 import GcpEvidenceScopeType2  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_3 import GcpEvidenceScopeType3  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_4 import GcpEvidenceScopeType4  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_5 import GcpEvidenceScopeType5  # noqa: PLC0415
        from ..models.gcp_evidence_scope_type_6 import GcpEvidenceScopeType6  # noqa: PLC0415

        bound = self.bound

        environment_id = str(self.environment_id)

        id = str(self.id)

        permission_manifest_version = self.permission_manifest_version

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

        service_account = self.service_account

        trusted_google_principals = self.trusted_google_principals

        workload_identity_audience = self.workload_identity_audience

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        trusted_aws_principal: None | str | Unset
        if isinstance(self.trusted_aws_principal, Unset):
            trusted_aws_principal = UNSET
        else:
            trusted_aws_principal = self.trusted_aws_principal

        unused_acknowledged_at: None | str | Unset
        if isinstance(self.unused_acknowledged_at, Unset):
            unused_acknowledged_at = UNSET
        elif isinstance(self.unused_acknowledged_at, datetime.datetime):
            unused_acknowledged_at = self.unused_acknowledged_at.isoformat()
        else:
            unused_acknowledged_at = self.unused_acknowledged_at

        verify_detail: None | str | Unset
        if isinstance(self.verify_detail, Unset):
            verify_detail = UNSET
        else:
            verify_detail = self.verify_detail

        verify_state: (
            Literal["EMPTY"]
            | Literal["FAILING"]
            | Literal["PENDING"]
            | Literal["USABLE"]
            | None
            | Unset
        )
        if isinstance(self.verify_state, Unset):
            verify_state = UNSET
        else:
            verify_state = self.verify_state

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bound": bound,
                "environment_id": environment_id,
                "id": id,
                "permission_manifest_version": permission_manifest_version,
                "population": population,
                "project_id": project_id,
                "project_number": project_number,
                "service_account": service_account,
                "trusted_google_principals": trusted_google_principals,
                "workload_identity_audience": workload_identity_audience,
            }
        )
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at
        if trusted_aws_principal is not UNSET:
            field_dict["trusted_aws_principal"] = trusted_aws_principal
        if unused_acknowledged_at is not UNSET:
            field_dict["unused_acknowledged_at"] = unused_acknowledged_at
        if verify_detail is not UNSET:
            field_dict["verify_detail"] = verify_detail
        if verify_state is not UNSET:
            field_dict["verify_state"] = verify_state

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
        bound = d.pop("bound")

        environment_id = UUID(d.pop("environment_id"))

        id = UUID(d.pop("id"))

        permission_manifest_version = d.pop("permission_manifest_version")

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

        service_account = d.pop("service_account")

        trusted_google_principals = cast(list[str], d.pop("trusted_google_principals"))

        workload_identity_audience = d.pop("workload_identity_audience")

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        def _parse_trusted_aws_principal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        trusted_aws_principal = _parse_trusted_aws_principal(d.pop("trusted_aws_principal", UNSET))

        def _parse_unused_acknowledged_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unused_acknowledged_at_type_0 = datetime.datetime.fromisoformat(data)

                return unused_acknowledged_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        unused_acknowledged_at = _parse_unused_acknowledged_at(
            d.pop("unused_acknowledged_at", UNSET)
        )

        def _parse_verify_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        verify_detail = _parse_verify_detail(d.pop("verify_detail", UNSET))

        def _parse_verify_state(
            data: object,
        ) -> (
            Literal["EMPTY"]
            | Literal["FAILING"]
            | Literal["PENDING"]
            | Literal["USABLE"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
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
            try:
                if not (type(data) is str and data == "EMPTY"):
                    raise TypeError()
                componentsschemas_verify_state_type_3 = cast(Literal["EMPTY"], data)
                if componentsschemas_verify_state_type_3 != "EMPTY":
                    raise ValueError(
                        f"/components/schemas/VerifyState_type_3 must match const 'EMPTY', got '{componentsschemas_verify_state_type_3}'"
                    )
                return componentsschemas_verify_state_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["EMPTY"]
                | Literal["FAILING"]
                | Literal["PENDING"]
                | Literal["USABLE"]
                | None
                | Unset,
                data,
            )

        verify_state = _parse_verify_state(d.pop("verify_state", UNSET))

        gcp_evidence_connection = cls(
            bound=bound,
            environment_id=environment_id,
            id=id,
            permission_manifest_version=permission_manifest_version,
            population=population,
            project_id=project_id,
            project_number=project_number,
            service_account=service_account,
            trusted_google_principals=trusted_google_principals,
            workload_identity_audience=workload_identity_audience,
            revoked_at=revoked_at,
            trusted_aws_principal=trusted_aws_principal,
            unused_acknowledged_at=unused_acknowledged_at,
            verify_detail=verify_detail,
            verify_state=verify_state,
        )

        gcp_evidence_connection.additional_properties = d
        return gcp_evidence_connection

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
