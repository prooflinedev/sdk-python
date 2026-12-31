from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.setup_diagnosis import SetupDiagnosis


T = TypeVar("T", bound="OnboardingConfiguredEnvironment")


@_attrs_define
class OnboardingConfiguredEnvironment:
    """The three lanes that make an environment reviewable, as one value. Every
    surface reads these rather than asking the database the same question in
    its own words.

       Attributes:
           binding_ready (bool):
           cloud_ready (bool):
           display_name (str):
           environment_id (UUID):
           evidence_ready (bool): Evidence is ready when the environment is `READY`, both other lanes
                are satisfied and, under Kian authority, Kian's inventory is ready.
           external_key (str):
           ready (bool):
           repository_ids (list[UUID]):
           diagnoses (list[SetupDiagnosis] | Unset): Structured cloud setup and inventory diagnoses for this environment,
                including refused AWS resource types, Azure refusal detail and Google
                Cloud health.
    """

    binding_ready: bool
    cloud_ready: bool
    display_name: str
    environment_id: UUID
    evidence_ready: bool
    external_key: str
    ready: bool
    repository_ids: list[UUID]
    diagnoses: list[SetupDiagnosis] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding_ready = self.binding_ready

        cloud_ready = self.cloud_ready

        display_name = self.display_name

        environment_id = str(self.environment_id)

        evidence_ready = self.evidence_ready

        external_key = self.external_key

        ready = self.ready

        repository_ids = []
        for repository_ids_item_data in self.repository_ids:
            repository_ids_item = str(repository_ids_item_data)
            repository_ids.append(repository_ids_item)

        diagnoses: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.diagnoses, Unset):
            diagnoses = []
            for diagnoses_item_data in self.diagnoses:
                diagnoses_item = diagnoses_item_data.to_dict()
                diagnoses.append(diagnoses_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "binding_ready": binding_ready,
                "cloud_ready": cloud_ready,
                "display_name": display_name,
                "environment_id": environment_id,
                "evidence_ready": evidence_ready,
                "external_key": external_key,
                "ready": ready,
                "repository_ids": repository_ids,
            }
        )
        if diagnoses is not UNSET:
            field_dict["diagnoses"] = diagnoses

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.setup_diagnosis import SetupDiagnosis  # noqa: PLC0415

        d = dict(src_dict)
        binding_ready = d.pop("binding_ready")

        cloud_ready = d.pop("cloud_ready")

        display_name = d.pop("display_name")

        environment_id = UUID(d.pop("environment_id"))

        evidence_ready = d.pop("evidence_ready")

        external_key = d.pop("external_key")

        ready = d.pop("ready")

        repository_ids = []
        _repository_ids = d.pop("repository_ids")
        for repository_ids_item_data in _repository_ids:
            repository_ids_item = UUID(repository_ids_item_data)

            repository_ids.append(repository_ids_item)

        _diagnoses = d.pop("diagnoses", UNSET)
        diagnoses: list[SetupDiagnosis] | Unset = UNSET
        if _diagnoses is not UNSET:
            diagnoses = []
            for diagnoses_item_data in _diagnoses:
                diagnoses_item = SetupDiagnosis.from_dict(diagnoses_item_data)

                diagnoses.append(diagnoses_item)

        onboarding_configured_environment = cls(
            binding_ready=binding_ready,
            cloud_ready=cloud_ready,
            display_name=display_name,
            environment_id=environment_id,
            evidence_ready=evidence_ready,
            external_key=external_key,
            ready=ready,
            repository_ids=repository_ids,
            diagnoses=diagnoses,
        )

        onboarding_configured_environment.additional_properties = d
        return onboarding_configured_environment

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
