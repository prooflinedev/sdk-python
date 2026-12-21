from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.evidence_kind import EvidenceKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupAgentCloudEvidence")


@_attrs_define
class SetupAgentCloudEvidence:
    """One cloud source a set-up environment declares, as a sentence names it.

    Attributes:
        source (str): "AWS account 123456789012", "Cloud Run evidence in Google Cloud project p".
        state (Literal['NEEDS_ACTION'] | Literal['NOT_CONNECTED'] | Literal['READING'] | Literal['REFUSED'] |
            Literal['UNCOLLECTED'] | Literal['UNUSED'] | Literal['WAITING']):
        google_cloud (EvidenceKind | None | Unset): The Google Cloud evidence kind the source reads; none for an AWS
             account.
        operation (str | Unset):
    """

    source: str
    state: (
        Literal["NEEDS_ACTION"]
        | Literal["NOT_CONNECTED"]
        | Literal["READING"]
        | Literal["REFUSED"]
        | Literal["UNCOLLECTED"]
        | Literal["UNUSED"]
        | Literal["WAITING"]
    )
    google_cloud: EvidenceKind | None | Unset = UNSET
    operation: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source

        state: (
            Literal["NEEDS_ACTION"]
            | Literal["NOT_CONNECTED"]
            | Literal["READING"]
            | Literal["REFUSED"]
            | Literal["UNCOLLECTED"]
            | Literal["UNUSED"]
            | Literal["WAITING"]
        )
        state = self.state

        google_cloud: None | str | Unset
        if isinstance(self.google_cloud, Unset):
            google_cloud = UNSET
        elif isinstance(self.google_cloud, EvidenceKind):
            google_cloud = self.google_cloud.value
        else:
            google_cloud = self.google_cloud

        operation = self.operation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "state": state,
            }
        )
        if google_cloud is not UNSET:
            field_dict["google_cloud"] = google_cloud
        if operation is not UNSET:
            field_dict["operation"] = operation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = d.pop("source")

        def _parse_state(
            data: object,
        ) -> (
            Literal["NEEDS_ACTION"]
            | Literal["NOT_CONNECTED"]
            | Literal["READING"]
            | Literal["REFUSED"]
            | Literal["UNCOLLECTED"]
            | Literal["UNUSED"]
            | Literal["WAITING"]
        ):
            try:
                if not (type(data) is str and data == "READING"):
                    raise TypeError()
                componentsschemas_setup_agent_cloud_evidence_state_type_0 = cast(
                    Literal["READING"], data
                )
                if componentsschemas_setup_agent_cloud_evidence_state_type_0 != "READING":
                    raise ValueError(
                        f"/components/schemas/SetupAgentCloudEvidenceState_type_0 must match const 'READING', got '{componentsschemas_setup_agent_cloud_evidence_state_type_0}'"
                    )
                return componentsschemas_setup_agent_cloud_evidence_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NOT_CONNECTED"):
                    raise TypeError()
                componentsschemas_setup_agent_cloud_evidence_state_type_1 = cast(
                    Literal["NOT_CONNECTED"], data
                )
                if componentsschemas_setup_agent_cloud_evidence_state_type_1 != "NOT_CONNECTED":
                    raise ValueError(
                        f"/components/schemas/SetupAgentCloudEvidenceState_type_1 must match const 'NOT_CONNECTED', got '{componentsschemas_setup_agent_cloud_evidence_state_type_1}'"
                    )
                return componentsschemas_setup_agent_cloud_evidence_state_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "WAITING"):
                    raise TypeError()
                componentsschemas_setup_agent_cloud_evidence_state_type_2 = cast(
                    Literal["WAITING"], data
                )
                if componentsschemas_setup_agent_cloud_evidence_state_type_2 != "WAITING":
                    raise ValueError(
                        f"/components/schemas/SetupAgentCloudEvidenceState_type_2 must match const 'WAITING', got '{componentsschemas_setup_agent_cloud_evidence_state_type_2}'"
                    )
                return componentsschemas_setup_agent_cloud_evidence_state_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NEEDS_ACTION"):
                    raise TypeError()
                componentsschemas_setup_agent_cloud_evidence_state_type_3 = cast(
                    Literal["NEEDS_ACTION"], data
                )
                if componentsschemas_setup_agent_cloud_evidence_state_type_3 != "NEEDS_ACTION":
                    raise ValueError(
                        f"/components/schemas/SetupAgentCloudEvidenceState_type_3 must match const 'NEEDS_ACTION', got '{componentsschemas_setup_agent_cloud_evidence_state_type_3}'"
                    )
                return componentsschemas_setup_agent_cloud_evidence_state_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REFUSED"):
                    raise TypeError()
                componentsschemas_setup_agent_cloud_evidence_state_type_4 = cast(
                    Literal["REFUSED"], data
                )
                if componentsschemas_setup_agent_cloud_evidence_state_type_4 != "REFUSED":
                    raise ValueError(
                        f"/components/schemas/SetupAgentCloudEvidenceState_type_4 must match const 'REFUSED', got '{componentsschemas_setup_agent_cloud_evidence_state_type_4}'"
                    )
                return componentsschemas_setup_agent_cloud_evidence_state_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNUSED"):
                    raise TypeError()
                componentsschemas_setup_agent_cloud_evidence_state_type_5 = cast(
                    Literal["UNUSED"], data
                )
                if componentsschemas_setup_agent_cloud_evidence_state_type_5 != "UNUSED":
                    raise ValueError(
                        f"/components/schemas/SetupAgentCloudEvidenceState_type_5 must match const 'UNUSED', got '{componentsschemas_setup_agent_cloud_evidence_state_type_5}'"
                    )
                return componentsschemas_setup_agent_cloud_evidence_state_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "UNCOLLECTED"):
                raise TypeError()
            componentsschemas_setup_agent_cloud_evidence_state_type_6 = cast(
                Literal["UNCOLLECTED"], data
            )
            if componentsschemas_setup_agent_cloud_evidence_state_type_6 != "UNCOLLECTED":
                raise ValueError(
                    f"/components/schemas/SetupAgentCloudEvidenceState_type_6 must match const 'UNCOLLECTED', got '{componentsschemas_setup_agent_cloud_evidence_state_type_6}'"
                )
            return componentsschemas_setup_agent_cloud_evidence_state_type_6

        state = _parse_state(d.pop("state"))

        def _parse_google_cloud(data: object) -> EvidenceKind | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                google_cloud_type_0 = EvidenceKind(data)

                return google_cloud_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EvidenceKind | None | Unset, data)

        google_cloud = _parse_google_cloud(d.pop("google_cloud", UNSET))

        operation = d.pop("operation", UNSET)

        setup_agent_cloud_evidence = cls(
            source=source,
            state=state,
            google_cloud=google_cloud,
            operation=operation,
        )

        setup_agent_cloud_evidence.additional_properties = d
        return setup_agent_cloud_evidence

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
