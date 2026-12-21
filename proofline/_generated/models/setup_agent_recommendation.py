from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SetupAgentRecommendation")


@_attrs_define
class SetupAgentRecommendation:
    """Why the server offers a settings form now, from the organization's own
    records. The model chooses whether to open it, never what it says.

       Attributes:
           reason (str): One sentence stating the observed fact.
           target (Literal['AGENT_IDENTITIES'] | Literal['ARCHITECTURE_DOCUMENT'] | Literal['CODEBASE_PAGES'] |
               Literal['DEEP_REVIEW_BUDGET'] | Literal['DEPLOYMENT_GATE'] | Literal['GUIDELINE_PATHS'] |
               Literal['ISSUE_ENRICHMENT'] | Literal['LICENSE_POLICY'] | Literal['MERGE_GATE'] | Literal['PREMERGE_CHECK'] |
               Literal['REPOSITORY_CLUSTERS'] | Literal['REVIEW_DEFAULTS'] | Literal['REVIEW_SCOPE'] |
               Literal['SENSITIVE_PATHS'] | Literal['SLACK'] | Literal['SPEND_LIMIT'] | Literal['UNLINKED_REPOSITORIES'] |
               Literal['UNUSED_CLOUD_CONNECTION']): The settings form a recommendation opens. Each names an existing native
                form; the person still makes every change there.
           aws_connection_ids (list[UUID] | Unset): The AWS connections the fact names, when it names any.
           repository_ids (list[UUID] | Unset): The repositories the fact names, when it names any.
    """

    reason: str
    target: (
        Literal["AGENT_IDENTITIES"]
        | Literal["ARCHITECTURE_DOCUMENT"]
        | Literal["CODEBASE_PAGES"]
        | Literal["DEEP_REVIEW_BUDGET"]
        | Literal["DEPLOYMENT_GATE"]
        | Literal["GUIDELINE_PATHS"]
        | Literal["ISSUE_ENRICHMENT"]
        | Literal["LICENSE_POLICY"]
        | Literal["MERGE_GATE"]
        | Literal["PREMERGE_CHECK"]
        | Literal["REPOSITORY_CLUSTERS"]
        | Literal["REVIEW_DEFAULTS"]
        | Literal["REVIEW_SCOPE"]
        | Literal["SENSITIVE_PATHS"]
        | Literal["SLACK"]
        | Literal["SPEND_LIMIT"]
        | Literal["UNLINKED_REPOSITORIES"]
        | Literal["UNUSED_CLOUD_CONNECTION"]
    )
    aws_connection_ids: list[UUID] | Unset = UNSET
    repository_ids: list[UUID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        target: (
            Literal["AGENT_IDENTITIES"]
            | Literal["ARCHITECTURE_DOCUMENT"]
            | Literal["CODEBASE_PAGES"]
            | Literal["DEEP_REVIEW_BUDGET"]
            | Literal["DEPLOYMENT_GATE"]
            | Literal["GUIDELINE_PATHS"]
            | Literal["ISSUE_ENRICHMENT"]
            | Literal["LICENSE_POLICY"]
            | Literal["MERGE_GATE"]
            | Literal["PREMERGE_CHECK"]
            | Literal["REPOSITORY_CLUSTERS"]
            | Literal["REVIEW_DEFAULTS"]
            | Literal["REVIEW_SCOPE"]
            | Literal["SENSITIVE_PATHS"]
            | Literal["SLACK"]
            | Literal["SPEND_LIMIT"]
            | Literal["UNLINKED_REPOSITORIES"]
            | Literal["UNUSED_CLOUD_CONNECTION"]
        )
        target = self.target

        aws_connection_ids: list[str] | Unset = UNSET
        if not isinstance(self.aws_connection_ids, Unset):
            aws_connection_ids = []
            for aws_connection_ids_item_data in self.aws_connection_ids:
                aws_connection_ids_item = str(aws_connection_ids_item_data)
                aws_connection_ids.append(aws_connection_ids_item)

        repository_ids: list[str] | Unset = UNSET
        if not isinstance(self.repository_ids, Unset):
            repository_ids = []
            for repository_ids_item_data in self.repository_ids:
                repository_ids_item = str(repository_ids_item_data)
                repository_ids.append(repository_ids_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "target": target,
            }
        )
        if aws_connection_ids is not UNSET:
            field_dict["aws_connection_ids"] = aws_connection_ids
        if repository_ids is not UNSET:
            field_dict["repository_ids"] = repository_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        def _parse_target(
            data: object,
        ) -> (
            Literal["AGENT_IDENTITIES"]
            | Literal["ARCHITECTURE_DOCUMENT"]
            | Literal["CODEBASE_PAGES"]
            | Literal["DEEP_REVIEW_BUDGET"]
            | Literal["DEPLOYMENT_GATE"]
            | Literal["GUIDELINE_PATHS"]
            | Literal["ISSUE_ENRICHMENT"]
            | Literal["LICENSE_POLICY"]
            | Literal["MERGE_GATE"]
            | Literal["PREMERGE_CHECK"]
            | Literal["REPOSITORY_CLUSTERS"]
            | Literal["REVIEW_DEFAULTS"]
            | Literal["REVIEW_SCOPE"]
            | Literal["SENSITIVE_PATHS"]
            | Literal["SLACK"]
            | Literal["SPEND_LIMIT"]
            | Literal["UNLINKED_REPOSITORIES"]
            | Literal["UNUSED_CLOUD_CONNECTION"]
        ):
            try:
                if not (type(data) is str and data == "UNLINKED_REPOSITORIES"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_0 = cast(
                    Literal["UNLINKED_REPOSITORIES"], data
                )
                if (
                    componentsschemas_setup_agent_recommendation_target_type_0
                    != "UNLINKED_REPOSITORIES"
                ):
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_0 must match const 'UNLINKED_REPOSITORIES', got '{componentsschemas_setup_agent_recommendation_target_type_0}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DEPLOYMENT_GATE"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_1 = cast(
                    Literal["DEPLOYMENT_GATE"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_1 != "DEPLOYMENT_GATE":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_1 must match const 'DEPLOYMENT_GATE', got '{componentsschemas_setup_agent_recommendation_target_type_1}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MERGE_GATE"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_2 = cast(
                    Literal["MERGE_GATE"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_2 != "MERGE_GATE":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_2 must match const 'MERGE_GATE', got '{componentsschemas_setup_agent_recommendation_target_type_2}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REVIEW_DEFAULTS"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_3 = cast(
                    Literal["REVIEW_DEFAULTS"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_3 != "REVIEW_DEFAULTS":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_3 must match const 'REVIEW_DEFAULTS', got '{componentsschemas_setup_agent_recommendation_target_type_3}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "AGENT_IDENTITIES"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_4 = cast(
                    Literal["AGENT_IDENTITIES"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_4 != "AGENT_IDENTITIES":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_4 must match const 'AGENT_IDENTITIES', got '{componentsschemas_setup_agent_recommendation_target_type_4}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SPEND_LIMIT"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_5 = cast(
                    Literal["SPEND_LIMIT"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_5 != "SPEND_LIMIT":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_5 must match const 'SPEND_LIMIT', got '{componentsschemas_setup_agent_recommendation_target_type_5}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ARCHITECTURE_DOCUMENT"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_6 = cast(
                    Literal["ARCHITECTURE_DOCUMENT"], data
                )
                if (
                    componentsschemas_setup_agent_recommendation_target_type_6
                    != "ARCHITECTURE_DOCUMENT"
                ):
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_6 must match const 'ARCHITECTURE_DOCUMENT', got '{componentsschemas_setup_agent_recommendation_target_type_6}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNUSED_CLOUD_CONNECTION"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_7 = cast(
                    Literal["UNUSED_CLOUD_CONNECTION"], data
                )
                if (
                    componentsschemas_setup_agent_recommendation_target_type_7
                    != "UNUSED_CLOUD_CONNECTION"
                ):
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_7 must match const 'UNUSED_CLOUD_CONNECTION', got '{componentsschemas_setup_agent_recommendation_target_type_7}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_7
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_CLUSTERS"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_8 = cast(
                    Literal["REPOSITORY_CLUSTERS"], data
                )
                if (
                    componentsschemas_setup_agent_recommendation_target_type_8
                    != "REPOSITORY_CLUSTERS"
                ):
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_8 must match const 'REPOSITORY_CLUSTERS', got '{componentsschemas_setup_agent_recommendation_target_type_8}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_8
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "ISSUE_ENRICHMENT"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_9 = cast(
                    Literal["ISSUE_ENRICHMENT"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_9 != "ISSUE_ENRICHMENT":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_9 must match const 'ISSUE_ENRICHMENT', got '{componentsschemas_setup_agent_recommendation_target_type_9}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_9
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "DEEP_REVIEW_BUDGET"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_10 = cast(
                    Literal["DEEP_REVIEW_BUDGET"], data
                )
                if (
                    componentsschemas_setup_agent_recommendation_target_type_10
                    != "DEEP_REVIEW_BUDGET"
                ):
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_10 must match const 'DEEP_REVIEW_BUDGET', got '{componentsschemas_setup_agent_recommendation_target_type_10}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_10
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "LICENSE_POLICY"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_11 = cast(
                    Literal["LICENSE_POLICY"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_11 != "LICENSE_POLICY":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_11 must match const 'LICENSE_POLICY', got '{componentsschemas_setup_agent_recommendation_target_type_11}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_11
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "PREMERGE_CHECK"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_12 = cast(
                    Literal["PREMERGE_CHECK"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_12 != "PREMERGE_CHECK":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_12 must match const 'PREMERGE_CHECK', got '{componentsschemas_setup_agent_recommendation_target_type_12}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_12
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CODEBASE_PAGES"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_13 = cast(
                    Literal["CODEBASE_PAGES"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_13 != "CODEBASE_PAGES":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_13 must match const 'CODEBASE_PAGES', got '{componentsschemas_setup_agent_recommendation_target_type_13}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_13
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REVIEW_SCOPE"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_14 = cast(
                    Literal["REVIEW_SCOPE"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_14 != "REVIEW_SCOPE":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_14 must match const 'REVIEW_SCOPE', got '{componentsschemas_setup_agent_recommendation_target_type_14}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_14
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "GUIDELINE_PATHS"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_15 = cast(
                    Literal["GUIDELINE_PATHS"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_15 != "GUIDELINE_PATHS":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_15 must match const 'GUIDELINE_PATHS', got '{componentsschemas_setup_agent_recommendation_target_type_15}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_15
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "SENSITIVE_PATHS"):
                    raise TypeError()
                componentsschemas_setup_agent_recommendation_target_type_16 = cast(
                    Literal["SENSITIVE_PATHS"], data
                )
                if componentsschemas_setup_agent_recommendation_target_type_16 != "SENSITIVE_PATHS":
                    raise ValueError(
                        f"/components/schemas/SetupAgentRecommendationTarget_type_16 must match const 'SENSITIVE_PATHS', got '{componentsschemas_setup_agent_recommendation_target_type_16}'"
                    )
                return componentsschemas_setup_agent_recommendation_target_type_16
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "SLACK"):
                raise TypeError()
            componentsschemas_setup_agent_recommendation_target_type_17 = cast(
                Literal["SLACK"], data
            )
            if componentsschemas_setup_agent_recommendation_target_type_17 != "SLACK":
                raise ValueError(
                    f"/components/schemas/SetupAgentRecommendationTarget_type_17 must match const 'SLACK', got '{componentsschemas_setup_agent_recommendation_target_type_17}'"
                )
            return componentsschemas_setup_agent_recommendation_target_type_17

        target = _parse_target(d.pop("target"))

        _aws_connection_ids = d.pop("aws_connection_ids", UNSET)
        aws_connection_ids: list[UUID] | Unset = UNSET
        if _aws_connection_ids is not UNSET:
            aws_connection_ids = []
            for aws_connection_ids_item_data in _aws_connection_ids:
                aws_connection_ids_item = UUID(aws_connection_ids_item_data)

                aws_connection_ids.append(aws_connection_ids_item)

        _repository_ids = d.pop("repository_ids", UNSET)
        repository_ids: list[UUID] | Unset = UNSET
        if _repository_ids is not UNSET:
            repository_ids = []
            for repository_ids_item_data in _repository_ids:
                repository_ids_item = UUID(repository_ids_item_data)

                repository_ids.append(repository_ids_item)

        setup_agent_recommendation = cls(
            reason=reason,
            target=target,
            aws_connection_ids=aws_connection_ids,
            repository_ids=repository_ids,
        )

        setup_agent_recommendation.additional_properties = d
        return setup_agent_recommendation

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
