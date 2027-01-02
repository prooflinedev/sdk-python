from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agentic_qa_issue_result import AgenticQaIssueResult
    from ..models.agentic_qa_observation_result import AgenticQaObservationResult


T = TypeVar("T", bound="AgenticQaFindingDetail")


@_attrs_define
class AgenticQaFindingDetail:
    """
    Attributes:
        id (UUID):
        observations (list[AgenticQaObservationResult]):
        report (str):
        setup_id (UUID):
        publication (AgenticQaIssueResult | None | Unset):
    """

    id: UUID
    observations: list[AgenticQaObservationResult]
    report: str
    setup_id: UUID
    publication: AgenticQaIssueResult | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.agentic_qa_issue_result import AgenticQaIssueResult  # noqa: PLC0415

        id = str(self.id)

        observations = []
        for observations_item_data in self.observations:
            observations_item = observations_item_data.to_dict()
            observations.append(observations_item)

        report = self.report

        setup_id = str(self.setup_id)

        publication: dict[str, Any] | None | Unset
        if isinstance(self.publication, Unset):
            publication = UNSET
        elif isinstance(self.publication, AgenticQaIssueResult):
            publication = self.publication.to_dict()
        else:
            publication = self.publication

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "observations": observations,
                "report": report,
                "setup_id": setup_id,
            }
        )
        if publication is not UNSET:
            field_dict["publication"] = publication

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agentic_qa_issue_result import AgenticQaIssueResult  # noqa: PLC0415
        from ..models.agentic_qa_observation_result import AgenticQaObservationResult  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        observations = []
        _observations = d.pop("observations")
        for observations_item_data in _observations:
            observations_item = AgenticQaObservationResult.from_dict(observations_item_data)

            observations.append(observations_item)

        report = d.pop("report")

        setup_id = UUID(d.pop("setup_id"))

        def _parse_publication(data: object) -> AgenticQaIssueResult | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                publication_type_0 = AgenticQaIssueResult.from_dict(data)

                return publication_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AgenticQaIssueResult | None | Unset, data)

        publication = _parse_publication(d.pop("publication", UNSET))

        agentic_qa_finding_detail = cls(
            id=id,
            observations=observations,
            report=report,
            setup_id=setup_id,
            publication=publication,
        )

        agentic_qa_finding_detail.additional_properties = d
        return agentic_qa_finding_detail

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
