from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.agentic_qa_finding_category import AgenticQaFindingCategory
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agentic_qa_filing_summary import AgenticQaFilingSummary


T = TypeVar("T", bound="AgenticQaFindingResult")


@_attrs_define
class AgenticQaFindingResult:
    """
    Attributes:
        category (AgenticQaFindingCategory): Whether a finding is about what the site does or how it shows it.
        first_observed_at (datetime.datetime):
        id (UUID):
        last_observed_at (datetime.datetime):
        observations (int):
        classification (Literal['DECLINED_KNOWN'] | Literal['DUPLICATE'] | Literal['FUNCTIONAL_BUG'] |
            Literal['INTERMITTENT_OBSERVATION'] | Literal['PREFERENCE'] | Literal['UNCONFIRMED'] | Literal['VISUAL_DEFECT']
            | None | Unset):
        publication (AgenticQaFilingSummary | None | Unset):
    """

    category: AgenticQaFindingCategory
    first_observed_at: datetime.datetime
    id: UUID
    last_observed_at: datetime.datetime
    observations: int
    classification: (
        Literal["DECLINED_KNOWN"]
        | Literal["DUPLICATE"]
        | Literal["FUNCTIONAL_BUG"]
        | Literal["INTERMITTENT_OBSERVATION"]
        | Literal["PREFERENCE"]
        | Literal["UNCONFIRMED"]
        | Literal["VISUAL_DEFECT"]
        | None
        | Unset
    ) = UNSET
    publication: AgenticQaFilingSummary | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agentic_qa_filing_summary import AgenticQaFilingSummary  # noqa: PLC0415

        category = self.category.value

        first_observed_at = self.first_observed_at.isoformat()

        id = str(self.id)

        last_observed_at = self.last_observed_at.isoformat()

        observations = self.observations

        classification: (
            Literal["DECLINED_KNOWN"]
            | Literal["DUPLICATE"]
            | Literal["FUNCTIONAL_BUG"]
            | Literal["INTERMITTENT_OBSERVATION"]
            | Literal["PREFERENCE"]
            | Literal["UNCONFIRMED"]
            | Literal["VISUAL_DEFECT"]
            | None
            | Unset
        )
        if isinstance(self.classification, Unset):
            classification = UNSET
        else:
            classification = self.classification

        publication: dict[str, Any] | None | Unset
        if isinstance(self.publication, Unset):
            publication = UNSET
        elif isinstance(self.publication, AgenticQaFilingSummary):
            publication = self.publication.to_dict()
        else:
            publication = self.publication

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "category": category,
                "first_observed_at": first_observed_at,
                "id": id,
                "last_observed_at": last_observed_at,
                "observations": observations,
            }
        )
        if classification is not UNSET:
            field_dict["classification"] = classification
        if publication is not UNSET:
            field_dict["publication"] = publication

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agentic_qa_filing_summary import AgenticQaFilingSummary  # noqa: PLC0415

        d = dict(src_dict)
        category = AgenticQaFindingCategory(d.pop("category"))

        first_observed_at = datetime.datetime.fromisoformat(d.pop("first_observed_at"))

        id = UUID(d.pop("id"))

        last_observed_at = datetime.datetime.fromisoformat(d.pop("last_observed_at"))

        observations = d.pop("observations")

        def _parse_classification(
            data: object,
        ) -> (
            Literal["DECLINED_KNOWN"]
            | Literal["DUPLICATE"]
            | Literal["FUNCTIONAL_BUG"]
            | Literal["INTERMITTENT_OBSERVATION"]
            | Literal["PREFERENCE"]
            | Literal["UNCONFIRMED"]
            | Literal["VISUAL_DEFECT"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "FUNCTIONAL_BUG"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_0 = cast(
                    Literal["FUNCTIONAL_BUG"], data
                )
                if componentsschemas_agentic_qa_classification_type_0 != "FUNCTIONAL_BUG":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_0 must match const 'FUNCTIONAL_BUG', got '{componentsschemas_agentic_qa_classification_type_0}'"
                    )
                return componentsschemas_agentic_qa_classification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "VISUAL_DEFECT"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_1 = cast(
                    Literal["VISUAL_DEFECT"], data
                )
                if componentsschemas_agentic_qa_classification_type_1 != "VISUAL_DEFECT":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_1 must match const 'VISUAL_DEFECT', got '{componentsschemas_agentic_qa_classification_type_1}'"
                    )
                return componentsschemas_agentic_qa_classification_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DUPLICATE"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_2 = cast(
                    Literal["DUPLICATE"], data
                )
                if componentsschemas_agentic_qa_classification_type_2 != "DUPLICATE":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_2 must match const 'DUPLICATE', got '{componentsschemas_agentic_qa_classification_type_2}'"
                    )
                return componentsschemas_agentic_qa_classification_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DECLINED_KNOWN"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_3 = cast(
                    Literal["DECLINED_KNOWN"], data
                )
                if componentsschemas_agentic_qa_classification_type_3 != "DECLINED_KNOWN":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_3 must match const 'DECLINED_KNOWN', got '{componentsschemas_agentic_qa_classification_type_3}'"
                    )
                return componentsschemas_agentic_qa_classification_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "INTERMITTENT_OBSERVATION"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_4 = cast(
                    Literal["INTERMITTENT_OBSERVATION"], data
                )
                if componentsschemas_agentic_qa_classification_type_4 != "INTERMITTENT_OBSERVATION":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_4 must match const 'INTERMITTENT_OBSERVATION', got '{componentsschemas_agentic_qa_classification_type_4}'"
                    )
                return componentsschemas_agentic_qa_classification_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNCONFIRMED"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_5 = cast(
                    Literal["UNCONFIRMED"], data
                )
                if componentsschemas_agentic_qa_classification_type_5 != "UNCONFIRMED":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_5 must match const 'UNCONFIRMED', got '{componentsschemas_agentic_qa_classification_type_5}'"
                    )
                return componentsschemas_agentic_qa_classification_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PREFERENCE"):
                    raise TypeError()
                componentsschemas_agentic_qa_classification_type_6 = cast(
                    Literal["PREFERENCE"], data
                )
                if componentsschemas_agentic_qa_classification_type_6 != "PREFERENCE":
                    raise ValueError(
                        f"/components/schemas/AgenticQaClassification_type_6 must match const 'PREFERENCE', got '{componentsschemas_agentic_qa_classification_type_6}'"
                    )
                return componentsschemas_agentic_qa_classification_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["DECLINED_KNOWN"]
                | Literal["DUPLICATE"]
                | Literal["FUNCTIONAL_BUG"]
                | Literal["INTERMITTENT_OBSERVATION"]
                | Literal["PREFERENCE"]
                | Literal["UNCONFIRMED"]
                | Literal["VISUAL_DEFECT"]
                | None
                | Unset,
                data,
            )

        classification = _parse_classification(d.pop("classification", UNSET))

        def _parse_publication(data: object) -> AgenticQaFilingSummary | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                publication_type_0 = AgenticQaFilingSummary.from_dict(data)

                return publication_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgenticQaFilingSummary | None | Unset, data)

        publication = _parse_publication(d.pop("publication", UNSET))

        agentic_qa_finding_result = cls(
            category=category,
            first_observed_at=first_observed_at,
            id=id,
            last_observed_at=last_observed_at,
            observations=observations,
            classification=classification,
            publication=publication,
        )

        agentic_qa_finding_result.additional_properties = d
        return agentic_qa_finding_result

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
