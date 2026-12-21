from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="EnvironmentEvidenceReadiness")


@_attrs_define
class EnvironmentEvidenceReadiness:
    """Whether Kian can supply cloud evidence for the environment. Readiness alone does not mean the environment was
    checked.

        Attributes:
            connected (bool): The environment declares at least one cloud connection.
            display_name (str):
            environment_id (UUID):
            kian_evidence_ready (bool): Kian holds the environment's infrastructure authority and a ready
                 inventory of it, and its declared cloud is satisfied.
    """

    connected: bool
    display_name: str
    environment_id: UUID
    kian_evidence_ready: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connected = self.connected

        display_name = self.display_name

        environment_id = str(self.environment_id)

        kian_evidence_ready = self.kian_evidence_ready

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "connected": connected,
                "display_name": display_name,
                "environment_id": environment_id,
                "kian_evidence_ready": kian_evidence_ready,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connected = d.pop("connected")

        display_name = d.pop("display_name")

        environment_id = UUID(d.pop("environment_id"))

        kian_evidence_ready = d.pop("kian_evidence_ready")

        environment_evidence_readiness = cls(
            connected=connected,
            display_name=display_name,
            environment_id=environment_id,
            kian_evidence_ready=kian_evidence_ready,
        )

        environment_evidence_readiness.additional_properties = d
        return environment_evidence_readiness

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
