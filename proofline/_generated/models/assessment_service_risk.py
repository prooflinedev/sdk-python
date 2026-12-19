from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.assessment_risk_entity import AssessmentRiskEntity


T = TypeVar("T", bound="AssessmentServiceRisk")


@_attrs_define
class AssessmentServiceRisk:
    """
    Attributes:
        entities (list[AssessmentRiskEntity]): Up to ten distinct resources, ordered by Kian key.
        environment_key (str): The environment's address in the console.
        unlisted (int): How many additional distinct resources the check cites.
    """

    entities: list[AssessmentRiskEntity]
    environment_key: str
    unlisted: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entities = []
        for entities_item_data in self.entities:
            entities_item = entities_item_data.to_dict()
            entities.append(entities_item)

        environment_key = self.environment_key

        unlisted = self.unlisted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entities": entities,
                "environment_key": environment_key,
                "unlisted": unlisted,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.assessment_risk_entity import AssessmentRiskEntity  # noqa: PLC0415

        d = dict(src_dict)
        entities = []
        _entities = d.pop("entities")
        for entities_item_data in _entities:
            entities_item = AssessmentRiskEntity.from_dict(entities_item_data)

            entities.append(entities_item)

        environment_key = d.pop("environment_key")

        unlisted = d.pop("unlisted")

        assessment_service_risk = cls(
            entities=entities,
            environment_key=environment_key,
            unlisted=unlisted,
        )

        assessment_service_risk.additional_properties = d
        return assessment_service_risk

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
