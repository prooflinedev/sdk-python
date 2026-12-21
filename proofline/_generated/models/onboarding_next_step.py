from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.setup_agent_step_kind_type_0 import SetupAgentStepKindType0
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.onboarding_next_step_plan_config import OnboardingNextStepPlanConfig
    from ..models.setup_agent_cloud_evidence import SetupAgentCloudEvidence
    from ..models.setup_agent_recommendation import SetupAgentRecommendation


T = TypeVar("T", bound="OnboardingNextStep")


@_attrs_define
class OnboardingNextStep:
    """The server's next unfinished setup step, computed without a model turn.

    Attributes:
        id (str):
        kind (Literal['CONFIRM'] | Literal['CONNECT_GITHUB'] | Literal['FIRST_REVIEW'] | Literal['MODEL'] |
            Literal['RECOMMENDATION'] | Literal['REPOSITORIES'] | Literal['REPOSITORY_ACCESS'] | SetupAgentStepKindType0):
        label (str):
        reason (str): A server-written sentence explaining the action or named wait.
        state (Literal['OPEN'] | Literal['WAITING']):
        cloud_evidence (list[SetupAgentCloudEvidence] | Unset): A set-up environment's declared cloud sources and what
            each reads now.
             `saved_cloud` is what setup declared; a declared source is not a
             connection until this says it reads.
        draft_id (None | Unset | UUID):
        environment_key (None | str | Unset):
        operations (list[str] | Unset):
        person_action (None | str | Unset):
        plan_config (OnboardingNextStepPlanConfig | Unset):
        recommendation (None | SetupAgentRecommendation | Unset): Present on `RECOMMENDATION` steps only.
        repository_id (None | Unset | UUID):
        saved_cloud (Any | Unset):
        tools (list[str] | Unset):
    """

    id: str
    kind: (
        Literal["CONFIRM"]
        | Literal["CONNECT_GITHUB"]
        | Literal["FIRST_REVIEW"]
        | Literal["MODEL"]
        | Literal["RECOMMENDATION"]
        | Literal["REPOSITORIES"]
        | Literal["REPOSITORY_ACCESS"]
        | SetupAgentStepKindType0
    )
    label: str
    reason: str
    state: Literal["OPEN"] | Literal["WAITING"]
    cloud_evidence: list[SetupAgentCloudEvidence] | Unset = UNSET
    draft_id: None | Unset | UUID = UNSET
    environment_key: None | str | Unset = UNSET
    operations: list[str] | Unset = UNSET
    person_action: None | str | Unset = UNSET
    plan_config: OnboardingNextStepPlanConfig | Unset = UNSET
    recommendation: None | SetupAgentRecommendation | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    saved_cloud: Any | Unset = UNSET
    tools: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.setup_agent_recommendation import SetupAgentRecommendation  # noqa: PLC0415

        id = self.id

        kind: (
            Literal["CONFIRM"]
            | Literal["CONNECT_GITHUB"]
            | Literal["FIRST_REVIEW"]
            | Literal["MODEL"]
            | Literal["RECOMMENDATION"]
            | Literal["REPOSITORIES"]
            | Literal["REPOSITORY_ACCESS"]
            | str
        )
        if isinstance(self.kind, SetupAgentStepKindType0):
            kind = self.kind.value
        else:
            kind = self.kind

        label = self.label

        reason = self.reason

        state: Literal["OPEN"] | Literal["WAITING"]
        state = self.state

        cloud_evidence: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cloud_evidence, Unset):
            cloud_evidence = []
            for cloud_evidence_item_data in self.cloud_evidence:
                cloud_evidence_item = cloud_evidence_item_data.to_dict()
                cloud_evidence.append(cloud_evidence_item)

        draft_id: None | str | Unset
        if isinstance(self.draft_id, Unset):
            draft_id = UNSET
        elif isinstance(self.draft_id, UUID):
            draft_id = str(self.draft_id)
        else:
            draft_id = self.draft_id

        environment_key: None | str | Unset
        if isinstance(self.environment_key, Unset):
            environment_key = UNSET
        else:
            environment_key = self.environment_key

        operations: list[str] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = self.operations

        person_action: None | str | Unset
        if isinstance(self.person_action, Unset):
            person_action = UNSET
        else:
            person_action = self.person_action

        plan_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan_config, Unset):
            plan_config = self.plan_config.to_dict()

        recommendation: dict[str, Any] | None | Unset
        if isinstance(self.recommendation, Unset):
            recommendation = UNSET
        elif isinstance(self.recommendation, SetupAgentRecommendation):
            recommendation = self.recommendation.to_dict()
        else:
            recommendation = self.recommendation

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        saved_cloud = self.saved_cloud

        tools: list[str] | Unset = UNSET
        if not isinstance(self.tools, Unset):
            tools = self.tools

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "label": label,
                "reason": reason,
                "state": state,
            }
        )
        if cloud_evidence is not UNSET:
            field_dict["cloud_evidence"] = cloud_evidence
        if draft_id is not UNSET:
            field_dict["draft_id"] = draft_id
        if environment_key is not UNSET:
            field_dict["environment_key"] = environment_key
        if operations is not UNSET:
            field_dict["operations"] = operations
        if person_action is not UNSET:
            field_dict["person_action"] = person_action
        if plan_config is not UNSET:
            field_dict["plan_config"] = plan_config
        if recommendation is not UNSET:
            field_dict["recommendation"] = recommendation
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if saved_cloud is not UNSET:
            field_dict["saved_cloud"] = saved_cloud
        if tools is not UNSET:
            field_dict["tools"] = tools

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.onboarding_next_step_plan_config import OnboardingNextStepPlanConfig  # noqa: PLC0415
        from ..models.setup_agent_cloud_evidence import SetupAgentCloudEvidence  # noqa: PLC0415
        from ..models.setup_agent_recommendation import SetupAgentRecommendation  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        def _parse_kind(
            data: object,
        ) -> (
            Literal["CONFIRM"]
            | Literal["CONNECT_GITHUB"]
            | Literal["FIRST_REVIEW"]
            | Literal["MODEL"]
            | Literal["RECOMMENDATION"]
            | Literal["REPOSITORIES"]
            | Literal["REPOSITORY_ACCESS"]
            | SetupAgentStepKindType0
        ):
            try:
                if not isinstance(data, str):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_0 = SetupAgentStepKindType0(data)

                return componentsschemas_setup_agent_step_kind_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CONNECT_GITHUB"):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_1 = cast(
                    Literal["CONNECT_GITHUB"], data
                )
                if componentsschemas_setup_agent_step_kind_type_1 != "CONNECT_GITHUB":
                    raise ValueError(
                        f"/components/schemas/SetupAgentStepKind_type_1 must match const 'CONNECT_GITHUB', got '{componentsschemas_setup_agent_step_kind_type_1}'"
                    )
                return componentsschemas_setup_agent_step_kind_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "REPOSITORY_ACCESS"):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_2 = cast(
                    Literal["REPOSITORY_ACCESS"], data
                )
                if componentsschemas_setup_agent_step_kind_type_2 != "REPOSITORY_ACCESS":
                    raise ValueError(
                        f"/components/schemas/SetupAgentStepKind_type_2 must match const 'REPOSITORY_ACCESS', got '{componentsschemas_setup_agent_step_kind_type_2}'"
                    )
                return componentsschemas_setup_agent_step_kind_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "MODEL"):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_3 = cast(Literal["MODEL"], data)
                if componentsschemas_setup_agent_step_kind_type_3 != "MODEL":
                    raise ValueError(
                        f"/components/schemas/SetupAgentStepKind_type_3 must match const 'MODEL', got '{componentsschemas_setup_agent_step_kind_type_3}'"
                    )
                return componentsschemas_setup_agent_step_kind_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "CONFIRM"):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_4 = cast(Literal["CONFIRM"], data)
                if componentsschemas_setup_agent_step_kind_type_4 != "CONFIRM":
                    raise ValueError(
                        f"/components/schemas/SetupAgentStepKind_type_4 must match const 'CONFIRM', got '{componentsschemas_setup_agent_step_kind_type_4}'"
                    )
                return componentsschemas_setup_agent_step_kind_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "RECOMMENDATION"):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_5 = cast(
                    Literal["RECOMMENDATION"], data
                )
                if componentsschemas_setup_agent_step_kind_type_5 != "RECOMMENDATION":
                    raise ValueError(
                        f"/components/schemas/SetupAgentStepKind_type_5 must match const 'RECOMMENDATION', got '{componentsschemas_setup_agent_step_kind_type_5}'"
                    )
                return componentsschemas_setup_agent_step_kind_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "FIRST_REVIEW"):
                    raise TypeError()
                componentsschemas_setup_agent_step_kind_type_6 = cast(Literal["FIRST_REVIEW"], data)
                if componentsschemas_setup_agent_step_kind_type_6 != "FIRST_REVIEW":
                    raise ValueError(
                        f"/components/schemas/SetupAgentStepKind_type_6 must match const 'FIRST_REVIEW', got '{componentsschemas_setup_agent_step_kind_type_6}'"
                    )
                return componentsschemas_setup_agent_step_kind_type_6
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "REPOSITORIES"):
                raise TypeError()
            componentsschemas_setup_agent_step_kind_type_7 = cast(Literal["REPOSITORIES"], data)
            if componentsschemas_setup_agent_step_kind_type_7 != "REPOSITORIES":
                raise ValueError(
                    f"/components/schemas/SetupAgentStepKind_type_7 must match const 'REPOSITORIES', got '{componentsschemas_setup_agent_step_kind_type_7}'"
                )
            return componentsschemas_setup_agent_step_kind_type_7

        kind = _parse_kind(d.pop("kind"))

        label = d.pop("label")

        reason = d.pop("reason")

        def _parse_state(data: object) -> Literal["OPEN"] | Literal["WAITING"]:
            try:
                if not (type(data) is str and data == "OPEN"):
                    raise TypeError()
                componentsschemas_onboarding_next_step_state_type_0 = cast(Literal["OPEN"], data)
                if componentsschemas_onboarding_next_step_state_type_0 != "OPEN":
                    raise ValueError(
                        f"/components/schemas/OnboardingNextStepState_type_0 must match const 'OPEN', got '{componentsschemas_onboarding_next_step_state_type_0}'"
                    )
                return componentsschemas_onboarding_next_step_state_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not (type(data) is str and data == "WAITING"):
                raise TypeError()
            componentsschemas_onboarding_next_step_state_type_1 = cast(Literal["WAITING"], data)
            if componentsschemas_onboarding_next_step_state_type_1 != "WAITING":
                raise ValueError(
                    f"/components/schemas/OnboardingNextStepState_type_1 must match const 'WAITING', got '{componentsschemas_onboarding_next_step_state_type_1}'"
                )
            return componentsschemas_onboarding_next_step_state_type_1

        state = _parse_state(d.pop("state"))

        _cloud_evidence = d.pop("cloud_evidence", UNSET)
        cloud_evidence: list[SetupAgentCloudEvidence] | Unset = UNSET
        if _cloud_evidence is not UNSET:
            cloud_evidence = []
            for cloud_evidence_item_data in _cloud_evidence:
                cloud_evidence_item = SetupAgentCloudEvidence.from_dict(cloud_evidence_item_data)

                cloud_evidence.append(cloud_evidence_item)

        def _parse_draft_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                draft_id_type_0 = UUID(data)

                return draft_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        draft_id = _parse_draft_id(d.pop("draft_id", UNSET))

        def _parse_environment_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment_key = _parse_environment_key(d.pop("environment_key", UNSET))

        operations = cast(list[str], d.pop("operations", UNSET))

        def _parse_person_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        person_action = _parse_person_action(d.pop("person_action", UNSET))

        _plan_config = d.pop("plan_config", UNSET)
        plan_config: OnboardingNextStepPlanConfig | Unset
        if isinstance(_plan_config, Unset):
            plan_config = UNSET
        else:
            plan_config = OnboardingNextStepPlanConfig.from_dict(_plan_config)

        def _parse_recommendation(data: object) -> None | SetupAgentRecommendation | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                recommendation_type_0 = SetupAgentRecommendation.from_dict(data)

                return recommendation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupAgentRecommendation | Unset, data)

        recommendation = _parse_recommendation(d.pop("recommendation", UNSET))

        def _parse_repository_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                repository_id_type_0 = UUID(data)

                return repository_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        repository_id = _parse_repository_id(d.pop("repository_id", UNSET))

        saved_cloud = d.pop("saved_cloud", UNSET)

        tools = cast(list[str], d.pop("tools", UNSET))

        onboarding_next_step = cls(
            id=id,
            kind=kind,
            label=label,
            reason=reason,
            state=state,
            cloud_evidence=cloud_evidence,
            draft_id=draft_id,
            environment_key=environment_key,
            operations=operations,
            person_action=person_action,
            plan_config=plan_config,
            recommendation=recommendation,
            repository_id=repository_id,
            saved_cloud=saved_cloud,
            tools=tools,
        )

        onboarding_next_step.additional_properties = d
        return onboarding_next_step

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
