from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_failure_type_0 import ApplicationFailureType0
    from ..models.application_failure_type_1 import ApplicationFailureType1


T = TypeVar("T", bound="PolicyApplicationView")


@_attrs_define
class PolicyApplicationView:
    """
    Attributes:
        organization_id (UUID):
        outcome (Literal['CHANGED'] | Literal['FAILED'] | Literal['NOT_DELEGATED'] | Literal['UNCHANGED']): What
            applying one version did inside one organization.
        audit_event_id (None | Unset | UUID):
        failure (ApplicationFailureType0 | ApplicationFailureType1 | None | Unset): Present exactly when `outcome` is
            `FAILED`.
        id (None | Unset | UUID): The application row; absent when the application failed.
    """

    organization_id: UUID
    outcome: (
        Literal["CHANGED"] | Literal["FAILED"] | Literal["NOT_DELEGATED"] | Literal["UNCHANGED"]
    )
    audit_event_id: None | Unset | UUID = UNSET
    failure: ApplicationFailureType0 | ApplicationFailureType1 | None | Unset = UNSET
    id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.application_failure_type_0 import ApplicationFailureType0  # noqa: PLC0415
        from ..models.application_failure_type_1 import ApplicationFailureType1  # noqa: PLC0415

        organization_id = str(self.organization_id)

        outcome: (
            Literal["CHANGED"] | Literal["FAILED"] | Literal["NOT_DELEGATED"] | Literal["UNCHANGED"]
        )
        outcome = self.outcome

        audit_event_id: None | str | Unset
        if isinstance(self.audit_event_id, Unset):
            audit_event_id = UNSET
        elif isinstance(self.audit_event_id, UUID):
            audit_event_id = str(self.audit_event_id)
        else:
            audit_event_id = self.audit_event_id

        failure: dict[str, Any] | None | Unset
        if isinstance(self.failure, Unset):
            failure = UNSET
        elif isinstance(self.failure, ApplicationFailureType0):
            failure = self.failure.to_dict()
        elif isinstance(self.failure, ApplicationFailureType1):
            failure = self.failure.to_dict()
        else:
            failure = self.failure

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "organization_id": organization_id,
                "outcome": outcome,
            }
        )
        if audit_event_id is not UNSET:
            field_dict["audit_event_id"] = audit_event_id
        if failure is not UNSET:
            field_dict["failure"] = failure
        if id is not UNSET:
            field_dict["id"] = id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.application_failure_type_0 import ApplicationFailureType0  # noqa: PLC0415
        from ..models.application_failure_type_1 import ApplicationFailureType1  # noqa: PLC0415

        d = dict(src_dict)
        organization_id = UUID(d.pop("organization_id"))

        def _parse_outcome(
            data: object,
        ) -> (
            Literal["CHANGED"] | Literal["FAILED"] | Literal["NOT_DELEGATED"] | Literal["UNCHANGED"]
        ):
            try:
                if not (type(data) is str and data == "CHANGED"):
                    raise TypeError()
                componentsschemas_application_outcome_type_0 = cast(Literal["CHANGED"], data)
                if componentsschemas_application_outcome_type_0 != "CHANGED":
                    raise ValueError(
                        f"/components/schemas/ApplicationOutcome_type_0 must match const 'CHANGED', got '{componentsschemas_application_outcome_type_0}'"
                    )
                return componentsschemas_application_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNCHANGED"):
                    raise TypeError()
                componentsschemas_application_outcome_type_1 = cast(Literal["UNCHANGED"], data)
                if componentsschemas_application_outcome_type_1 != "UNCHANGED":
                    raise ValueError(
                        f"/components/schemas/ApplicationOutcome_type_1 must match const 'UNCHANGED', got '{componentsschemas_application_outcome_type_1}'"
                    )
                return componentsschemas_application_outcome_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NOT_DELEGATED"):
                    raise TypeError()
                componentsschemas_application_outcome_type_2 = cast(Literal["NOT_DELEGATED"], data)
                if componentsschemas_application_outcome_type_2 != "NOT_DELEGATED":
                    raise ValueError(
                        f"/components/schemas/ApplicationOutcome_type_2 must match const 'NOT_DELEGATED', got '{componentsschemas_application_outcome_type_2}'"
                    )
                return componentsschemas_application_outcome_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "FAILED"):
                raise TypeError()
            componentsschemas_application_outcome_type_3 = cast(Literal["FAILED"], data)
            if componentsschemas_application_outcome_type_3 != "FAILED":
                raise ValueError(
                    f"/components/schemas/ApplicationOutcome_type_3 must match const 'FAILED', got '{componentsschemas_application_outcome_type_3}'"
                )
            return componentsschemas_application_outcome_type_3

        outcome = _parse_outcome(d.pop("outcome"))

        def _parse_audit_event_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                audit_event_id_type_0 = UUID(data)

                return audit_event_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        audit_event_id = _parse_audit_event_id(d.pop("audit_event_id", UNSET))

        def _parse_failure(
            data: object,
        ) -> ApplicationFailureType0 | ApplicationFailureType1 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_application_failure_type_0 = ApplicationFailureType0.from_dict(
                    data
                )

                return componentsschemas_application_failure_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_application_failure_type_1 = ApplicationFailureType1.from_dict(
                    data
                )

                return componentsschemas_application_failure_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ApplicationFailureType0 | ApplicationFailureType1 | None | Unset, data)

        failure = _parse_failure(d.pop("failure", UNSET))

        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)

                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))

        policy_application_view = cls(
            organization_id=organization_id,
            outcome=outcome,
            audit_event_id=audit_event_id,
            failure=failure,
            id=id,
        )

        policy_application_view.additional_properties = d
        return policy_application_view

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
