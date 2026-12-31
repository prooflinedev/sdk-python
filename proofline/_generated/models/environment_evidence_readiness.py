from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.eks_setup_task import EksSetupTask
    from ..models.setup_diagnosis import SetupDiagnosis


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
            diagnoses (list[SetupDiagnosis] | Unset): Structured cloud setup and inventory diagnoses for this environment,
                 including refused AWS resource types, Azure refusal detail and Google
                 Cloud health.
            eks_tasks (list[EksSetupTask] | Unset): Workload read errors for the current EKS clusters and namespaces.
    """

    connected: bool
    display_name: str
    environment_id: UUID
    kian_evidence_ready: bool
    diagnoses: list[SetupDiagnosis] | Unset = UNSET
    eks_tasks: list[EksSetupTask] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connected = self.connected

        display_name = self.display_name

        environment_id = str(self.environment_id)

        kian_evidence_ready = self.kian_evidence_ready

        diagnoses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.diagnoses, Unset):
            diagnoses = []
            for diagnoses_item_data in self.diagnoses:
                diagnoses_item = diagnoses_item_data.to_dict()
                diagnoses.append(diagnoses_item)

        eks_tasks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.eks_tasks, Unset):
            eks_tasks = []
            for eks_tasks_item_data in self.eks_tasks:
                eks_tasks_item = eks_tasks_item_data.to_dict()
                eks_tasks.append(eks_tasks_item)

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
        if diagnoses is not UNSET:
            field_dict["diagnoses"] = diagnoses
        if eks_tasks is not UNSET:
            field_dict["eks_tasks"] = eks_tasks

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.eks_setup_task import EksSetupTask  # noqa: PLC0415
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

        d = dict(src_dict)
        connected = d.pop("connected")

        display_name = d.pop("display_name")

        environment_id = UUID(d.pop("environment_id"))

        kian_evidence_ready = d.pop("kian_evidence_ready")

        _diagnoses = d.pop("diagnoses", UNSET)
        diagnoses: list[SetupDiagnosis] | Unset = UNSET
        if _diagnoses is not UNSET:
            diagnoses = []
            for diagnoses_item_data in _diagnoses:
                diagnoses_item = SetupDiagnosis.from_dict(diagnoses_item_data)

                diagnoses.append(diagnoses_item)

        _eks_tasks = d.pop("eks_tasks", UNSET)
        eks_tasks: list[EksSetupTask] | Unset = UNSET
        if _eks_tasks is not UNSET:
            eks_tasks = []
            for eks_tasks_item_data in _eks_tasks:
                eks_tasks_item = EksSetupTask.from_dict(eks_tasks_item_data)

                eks_tasks.append(eks_tasks_item)

        environment_evidence_readiness = cls(
            connected=connected,
            display_name=display_name,
            environment_id=environment_id,
            kian_evidence_ready=kian_evidence_ready,
            diagnoses=diagnoses,
            eks_tasks=eks_tasks,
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
