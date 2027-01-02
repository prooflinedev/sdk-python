from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.code_lane_policy import CodeLanePolicy
from ..models.gitlab_connection import GitlabConnection
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.blocker import Blocker
    from ..models.delegated_setup_status_draft_revisions import DelegatedSetupStatusDraftRevisions
    from ..models.enrollment import Enrollment
    from ..models.environment_evidence_readiness import EnvironmentEvidenceReadiness
    from ..models.first_review_candidate_2 import FirstReviewCandidate2
    from ..models.onboarding_configured_environment import OnboardingConfiguredEnvironment
    from ..models.onboarding_cursor import OnboardingCursor
    from ..models.onboarding_developers import OnboardingDevelopers
    from ..models.onboarding_draft_state import OnboardingDraftState
    from ..models.onboarding_environment_draft import OnboardingEnvironmentDraft
    from ..models.onboarding_model_step import OnboardingModelStep
    from ..models.onboarding_next_step import OnboardingNextStep
    from ..models.onboarding_rung import OnboardingRung
    from ..models.requested_coverage import RequestedCoverage
    from ..models.setup_gap import SetupGap
    from ..models.setup_rail_step import SetupRailStep
    from ..models.setup_status_document import SetupStatusDocument
    from ..models.stopped_first_review import StoppedFirstReview


T = TypeVar("T", bound="DelegatedSetupStatus")


@_attrs_define
class DelegatedSetupStatus:
    """Setup progress and next steps for the browser session that approved the token.

    Attributes:
        activation_complete (bool): A pull request review has completed with a completed code assessment or
             an environment that was evidence-ready when the review started.
             This is the first-review milestone's criterion, except that a completed
             private first review of a closed change also counts here.
        blockers (list[Blocker]): Every prerequisite still open, at once, each naming its owner and its
             age. The list never stops at the first failing
             check, so one read shows every repair.
        can_finish (bool): Whether setup can finish. Complete or defer the environment steps and
             answer the Developers step by assigning a seat or skipping it.
             New hosted organizations start with automatic seat assignment enabled.
             Human authors can receive Free tier reviews without a seat unless an
             administrator removed theirs.
        code_review (CodeLanePolicy): Whether pull request and merge request reviews check the changed code
             for defects that do not depend on a target environment.

             New hosted organizations enable the code lane and automatic developer
             seat assignment by default. Free tier reviews use the organization's
             own provider key for model calls and spend no Proofline credits on them.
             Human authors need no seat for these reviews unless an administrator
             removed theirs. The code lane never replaces an environment assessment.
        configuration_complete (bool): Recorded completion remains true when current configuration needs repair.
        configured_environment_states (list[OnboardingConfiguredEnvironment]):
        console_url (str):
        cursor (OnboardingCursor): One person's position in setup.

             `active_repository_id` and `active_draft_id` are stored as written and
             resolved against the organization's document on every read. An id the
             document no longer holds reads as absent, which moves the reader one step
             up: to the environment list of the repository when its draft is gone, and
             to the setup summary when the repository itself is gone. A raw id is never
             served for something that cannot be named.
        developers (OnboardingDevelopers): What setup knows about who Proofline reviews.

             New hosted organizations assign developer seats automatically by default.
             When the effective review model uses the organization's own provider key,
             human authors can receive Free tier code reviews on pull requests and
             merge requests without a seat unless an administrator removed theirs.
             These model calls spend no Proofline credits.
        draft_states (list[OnboardingDraftState]):
        enrollments (list[Enrollment]):
        first_pull_request_review_complete (bool): The organization has a pull request review with completed status and
            a
             completion time. A private first review of a closed change counts; other
             evaluation reviews do not.
        first_review_candidates (list[FirstReviewCandidate2]): Open changes only, most recently updated first.
        gaps (list[SetupGap]): Setup gaps in stable set order.
        requested_coverage (list[RequestedCoverage]):
        revision (int):
        rungs (list[OnboardingRung]):
        step_url (str):
        steps (list[SetupRailStep]): Setup's progress rail: Sign in, Connect GitHub for GitHub organizations, Model,
            First review
             and Environment, always in that order and after setup finishes too.
        configuration_finished_at (datetime.datetime | None | Unset):
        confirmed_first_deployment (None | OnboardingConfiguredEnvironment | Unset): The confirmed first scope, resolved
            against current tenant configuration.
        deferred_repository_ids (list[UUID] | Unset):
        deployments_only_reviews (bool | Unset): Whether the organization's automatic reviews run on deployments only,
             so no pull request is reviewed automatically and `code_review` is
             `OFF`. Absent otherwise.
        draft_revisions (DelegatedSetupStatusDraftRevisions | Unset): Each draft's own revision, keyed by draft id.

             A draft with no entry has never been written with a per-draft
             revision. Its writes are held to the organization's revision.
        drafts (list[OnboardingEnvironmentDraft] | Unset):
        environment_evidence (list[EnvironmentEvidenceReadiness] | None | Unset): Each environment's cloud evidence
            readiness: whether it declares a
             cloud connection and whether Kian holds a ready inventory of it.
             Readiness never means the environment was checked.
             Every status read carries it; an older server omits it.
        first_review_closed_only (bool | Unset): True when a first review can run now and only on a closed pull
             request. The console starts that private review at the First review
             step; no agent tool does, and `request_review` refuses a closed pull
             request.
        github_installation_settings_url (None | str | Unset): The live installation's settings page on GitHub, where
            the owner of
             the GitHub account adds a repository back to the App. Present on a
             status read while `gaps` holds a repository-scoped
             `REPOSITORY_ACCESS_LOST` and the organization has a connected or
             suspended installation. Mutation responses omit it.
        github_repository_access_url (None | str | Unset):
        gitlab_connection (GitlabConnection | None | Unset): Group, project selection and background Read status for
            GitLab organizations.
        model (None | OnboardingModelStep | Unset): The optional Model step's state and latest stored check on a status
             read. Mutation responses omit this field; read status again after
             saving.
        next_step (None | OnboardingNextStep | Unset): The next unfinished step on a status read, absent after setup
            finishes.
             Mutation responses omit this field; read status again after saving.
        onboarding_session_available (bool | Unset): The console can follow the shared onboarding session and send chat
             turns that require a recorded choice before any write.
        refresh_after_ms (int | None | Unset): How long the client should wait before reading again: the shortest
             wait Proofline itself owns, bounded to 2 to 30 seconds, or 30 seconds
             while the first review waits for a pull request to open. Absent when
             every open wait is on a person, and then the client does not poll.
        saved_at (datetime.datetime | None | Unset): When setup configuration was last saved, absent before the first
            save.
             The Inbox measures how long unfinished setup has waited from it.
        selected_repository_ids (list[UUID] | Unset):
        setup_prompt (bool | Unset): True on a status read while the organization sets up from the
             coding-agent prompt and setup is unfinished or finished by a recorded
             first pull request review: the console then shows the prompt that
             installs the CLI and runs `proofline init`, with that completion, in
             place of the setup page. Mutation responses omit it.
        stopped_first_review (None | StoppedFirstReview | Unset): The latest customer pull request review that failed or
            ended
             incomplete, while no customer review has completed and none is
             running. Absent otherwise. It is no setup gap: the next pull request
             is reviewed as usual.
        requested_review (CodeLanePolicy | Unset): Whether pull request and merge request reviews check the changed code
             for defects that do not depend on a target environment.

             New hosted organizations enable the code lane and automatic developer
             seat assignment by default. Free tier reviews use the organization's
             own provider key for model calls and spend no Proofline credits on them.
             Human authors need no seat for these reviews unless an administrator
             removed theirs. The code lane never replaces an environment assessment. Default: CodeLanePolicy.OFF.
        finished_as (Literal['aws_inventory_declined'] | Literal['cloud_later'] | Literal['deployments_only'] |
            Literal['mixed_hosting'] | Literal['supported_cloud'] | Literal['unsupported_host_or_none'] | None | Unset):
            Server-evaluated setup completion kind, or null while setup is
             unfinished or on an unsupported source host.
        setup (None | SetupStatusDocument | Unset): Progress of every environment and the one thing to do next. Always
            sent;
             optional so that adding it breaks no published client.
    """

    activation_complete: bool
    blockers: list[Blocker]
    can_finish: bool
    code_review: CodeLanePolicy
    configuration_complete: bool
    configured_environment_states: list[OnboardingConfiguredEnvironment]
    console_url: str
    cursor: OnboardingCursor
    developers: OnboardingDevelopers
    draft_states: list[OnboardingDraftState]
    enrollments: list[Enrollment]
    first_pull_request_review_complete: bool
    first_review_candidates: list[FirstReviewCandidate2]
    gaps: list[SetupGap]
    requested_coverage: list[RequestedCoverage]
    revision: int
    rungs: list[OnboardingRung]
    step_url: str
    steps: list[SetupRailStep]
    configuration_finished_at: datetime.datetime | None | Unset = UNSET
    confirmed_first_deployment: None | OnboardingConfiguredEnvironment | Unset = UNSET
    deferred_repository_ids: list[UUID] | Unset = UNSET
    deployments_only_reviews: bool | Unset = UNSET
    draft_revisions: DelegatedSetupStatusDraftRevisions | Unset = UNSET
    drafts: list[OnboardingEnvironmentDraft] | Unset = UNSET
    environment_evidence: list[EnvironmentEvidenceReadiness] | None | Unset = UNSET
    first_review_closed_only: bool | Unset = UNSET
    github_installation_settings_url: None | str | Unset = UNSET
    github_repository_access_url: None | str | Unset = UNSET
    gitlab_connection: GitlabConnection | None | Unset = UNSET
    model: None | OnboardingModelStep | Unset = UNSET
    next_step: None | OnboardingNextStep | Unset = UNSET
    onboarding_session_available: bool | Unset = UNSET
    refresh_after_ms: int | None | Unset = UNSET
    saved_at: datetime.datetime | None | Unset = UNSET
    selected_repository_ids: list[UUID] | Unset = UNSET
    setup_prompt: bool | Unset = UNSET
    stopped_first_review: None | StoppedFirstReview | Unset = UNSET
    requested_review: CodeLanePolicy | Unset = CodeLanePolicy.OFF
    finished_as: (
        Literal["aws_inventory_declined"]
        | Literal["cloud_later"]
        | Literal["deployments_only"]
        | Literal["mixed_hosting"]
        | Literal["supported_cloud"]
        | Literal["unsupported_host_or_none"]
        | None
        | Unset
    ) = UNSET
    setup: None | SetupStatusDocument | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.onboarding_configured_environment import OnboardingConfiguredEnvironment  # noqa: PLC0415
        from ..models.onboarding_model_step import OnboardingModelStep  # noqa: PLC0415
        from ..models.onboarding_next_step import OnboardingNextStep  # noqa: PLC0415
        from ..models.setup_status_document import SetupStatusDocument  # noqa: PLC0415
        from ..models.stopped_first_review import StoppedFirstReview  # noqa: PLC0415

        activation_complete = self.activation_complete

        blockers = []
        for blockers_item_data in self.blockers:
            blockers_item = blockers_item_data.to_dict()
            blockers.append(blockers_item)

        can_finish = self.can_finish

        code_review = self.code_review.value

        configuration_complete = self.configuration_complete

        configured_environment_states = []
        for configured_environment_states_item_data in self.configured_environment_states:
            configured_environment_states_item = configured_environment_states_item_data.to_dict()
            configured_environment_states.append(configured_environment_states_item)

        console_url = self.console_url

        cursor = self.cursor.to_dict()

        developers = self.developers.to_dict()

        draft_states = []
        for draft_states_item_data in self.draft_states:
            draft_states_item = draft_states_item_data.to_dict()
            draft_states.append(draft_states_item)

        enrollments = []
        for enrollments_item_data in self.enrollments:
            enrollments_item = enrollments_item_data.to_dict()
            enrollments.append(enrollments_item)

        first_pull_request_review_complete = self.first_pull_request_review_complete

        first_review_candidates = []
        for first_review_candidates_item_data in self.first_review_candidates:
            first_review_candidates_item = first_review_candidates_item_data.to_dict()
            first_review_candidates.append(first_review_candidates_item)

        gaps = []
        for gaps_item_data in self.gaps:
            gaps_item = gaps_item_data.to_dict()
            gaps.append(gaps_item)

        requested_coverage = []
        for requested_coverage_item_data in self.requested_coverage:
            requested_coverage_item = requested_coverage_item_data.to_dict()
            requested_coverage.append(requested_coverage_item)

        revision = self.revision

        rungs = []
        for rungs_item_data in self.rungs:
            rungs_item = rungs_item_data.to_dict()
            rungs.append(rungs_item)

        step_url = self.step_url

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        configuration_finished_at: None | str | Unset
        if isinstance(self.configuration_finished_at, Unset):
            configuration_finished_at = UNSET
        elif isinstance(self.configuration_finished_at, datetime.datetime):
            configuration_finished_at = self.configuration_finished_at.isoformat()
        else:
            configuration_finished_at = self.configuration_finished_at

        confirmed_first_deployment: dict[str, Any] | None | Unset
        if isinstance(self.confirmed_first_deployment, Unset):
            confirmed_first_deployment = UNSET
        elif isinstance(self.confirmed_first_deployment, OnboardingConfiguredEnvironment):
            confirmed_first_deployment = self.confirmed_first_deployment.to_dict()
        else:
            confirmed_first_deployment = self.confirmed_first_deployment

        deferred_repository_ids: list[str] | Unset = UNSET
        if not isinstance(self.deferred_repository_ids, Unset):
            deferred_repository_ids = []
            for deferred_repository_ids_item_data in self.deferred_repository_ids:
                deferred_repository_ids_item = str(deferred_repository_ids_item_data)
                deferred_repository_ids.append(deferred_repository_ids_item)

        deployments_only_reviews = self.deployments_only_reviews

        draft_revisions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.draft_revisions, Unset):
            draft_revisions = self.draft_revisions.to_dict()

        drafts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.drafts, Unset):
            drafts = []
            for drafts_item_data in self.drafts:
                drafts_item = drafts_item_data.to_dict()
                drafts.append(drafts_item)

        environment_evidence: list[dict[str, Any]] | None | Unset
        if isinstance(self.environment_evidence, Unset):
            environment_evidence = UNSET
        elif isinstance(self.environment_evidence, list):
            environment_evidence = []
            for environment_evidence_type_0_item_data in self.environment_evidence:
                environment_evidence_type_0_item = environment_evidence_type_0_item_data.to_dict()
                environment_evidence.append(environment_evidence_type_0_item)

        else:
            environment_evidence = self.environment_evidence

        first_review_closed_only = self.first_review_closed_only

        github_installation_settings_url: None | str | Unset
        if isinstance(self.github_installation_settings_url, Unset):
            github_installation_settings_url = UNSET
        else:
            github_installation_settings_url = self.github_installation_settings_url

        github_repository_access_url: None | str | Unset
        if isinstance(self.github_repository_access_url, Unset):
            github_repository_access_url = UNSET
        else:
            github_repository_access_url = self.github_repository_access_url

        gitlab_connection: None | str | Unset
        if isinstance(self.gitlab_connection, Unset):
            gitlab_connection = UNSET
        elif isinstance(self.gitlab_connection, GitlabConnection):
            gitlab_connection = self.gitlab_connection.value
        else:
            gitlab_connection = self.gitlab_connection

        model: dict[str, Any] | None | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        elif isinstance(self.model, OnboardingModelStep):
            model = self.model.to_dict()
        else:
            model = self.model

        next_step: dict[str, Any] | None | Unset
        if isinstance(self.next_step, Unset):
            next_step = UNSET
        elif isinstance(self.next_step, OnboardingNextStep):
            next_step = self.next_step.to_dict()
        else:
            next_step = self.next_step

        onboarding_session_available = self.onboarding_session_available

        refresh_after_ms: int | None | Unset
        if isinstance(self.refresh_after_ms, Unset):
            refresh_after_ms = UNSET
        else:
            refresh_after_ms = self.refresh_after_ms

        saved_at: None | str | Unset
        if isinstance(self.saved_at, Unset):
            saved_at = UNSET
        elif isinstance(self.saved_at, datetime.datetime):
            saved_at = self.saved_at.isoformat()
        else:
            saved_at = self.saved_at

        selected_repository_ids: list[str] | Unset = UNSET
        if not isinstance(self.selected_repository_ids, Unset):
            selected_repository_ids = []
            for selected_repository_ids_item_data in self.selected_repository_ids:
                selected_repository_ids_item = str(selected_repository_ids_item_data)
                selected_repository_ids.append(selected_repository_ids_item)

        setup_prompt = self.setup_prompt

        stopped_first_review: dict[str, Any] | None | Unset
        if isinstance(self.stopped_first_review, Unset):
            stopped_first_review = UNSET
        elif isinstance(self.stopped_first_review, StoppedFirstReview):
            stopped_first_review = self.stopped_first_review.to_dict()
        else:
            stopped_first_review = self.stopped_first_review

        requested_review: str | Unset = UNSET
        if not isinstance(self.requested_review, Unset):
            requested_review = self.requested_review.value

        finished_as: (
            Literal["aws_inventory_declined"]
            | Literal["cloud_later"]
            | Literal["deployments_only"]
            | Literal["mixed_hosting"]
            | Literal["supported_cloud"]
            | Literal["unsupported_host_or_none"]
            | None
            | Unset
        )
        if isinstance(self.finished_as, Unset):
            finished_as = UNSET
        else:
            finished_as = self.finished_as

        setup: dict[str, Any] | None | Unset
        if isinstance(self.setup, Unset):
            setup = UNSET
        elif isinstance(self.setup, SetupStatusDocument):
            setup = self.setup.to_dict()
        else:
            setup = self.setup

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "activation_complete": activation_complete,
                "blockers": blockers,
                "can_finish": can_finish,
                "code_review": code_review,
                "configuration_complete": configuration_complete,
                "configured_environment_states": configured_environment_states,
                "console_url": console_url,
                "cursor": cursor,
                "developers": developers,
                "draft_states": draft_states,
                "enrollments": enrollments,
                "first_pull_request_review_complete": first_pull_request_review_complete,
                "first_review_candidates": first_review_candidates,
                "gaps": gaps,
                "requested_coverage": requested_coverage,
                "revision": revision,
                "rungs": rungs,
                "step_url": step_url,
                "steps": steps,
            }
        )
        if configuration_finished_at is not UNSET:
            field_dict["configuration_finished_at"] = configuration_finished_at
        if confirmed_first_deployment is not UNSET:
            field_dict["confirmed_first_deployment"] = confirmed_first_deployment
        if deferred_repository_ids is not UNSET:
            field_dict["deferred_repository_ids"] = deferred_repository_ids
        if deployments_only_reviews is not UNSET:
            field_dict["deployments_only_reviews"] = deployments_only_reviews
        if draft_revisions is not UNSET:
            field_dict["draft_revisions"] = draft_revisions
        if drafts is not UNSET:
            field_dict["drafts"] = drafts
        if environment_evidence is not UNSET:
            field_dict["environment_evidence"] = environment_evidence
        if first_review_closed_only is not UNSET:
            field_dict["first_review_closed_only"] = first_review_closed_only
        if github_installation_settings_url is not UNSET:
            field_dict["github_installation_settings_url"] = github_installation_settings_url
        if github_repository_access_url is not UNSET:
            field_dict["github_repository_access_url"] = github_repository_access_url
        if gitlab_connection is not UNSET:
            field_dict["gitlab_connection"] = gitlab_connection
        if model is not UNSET:
            field_dict["model"] = model
        if next_step is not UNSET:
            field_dict["next_step"] = next_step
        if onboarding_session_available is not UNSET:
            field_dict["onboarding_session_available"] = onboarding_session_available
        if refresh_after_ms is not UNSET:
            field_dict["refresh_after_ms"] = refresh_after_ms
        if saved_at is not UNSET:
            field_dict["saved_at"] = saved_at
        if selected_repository_ids is not UNSET:
            field_dict["selected_repository_ids"] = selected_repository_ids
        if setup_prompt is not UNSET:
            field_dict["setup_prompt"] = setup_prompt
        if stopped_first_review is not UNSET:
            field_dict["stopped_first_review"] = stopped_first_review
        if requested_review is not UNSET:
            field_dict["requested_review"] = requested_review
        if finished_as is not UNSET:
            field_dict["finished_as"] = finished_as
        if setup is not UNSET:
            field_dict["setup"] = setup

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.blocker import Blocker  # noqa: PLC0415
        from ..models.delegated_setup_status_draft_revisions import (
            DelegatedSetupStatusDraftRevisions,  # noqa: PLC0415
        )
        from ..models.enrollment import Enrollment  # noqa: PLC0415
        from ..models.environment_evidence_readiness import EnvironmentEvidenceReadiness  # noqa: PLC0415
        from ..models.first_review_candidate_2 import FirstReviewCandidate2  # noqa: PLC0415
        from ..models.onboarding_configured_environment import OnboardingConfiguredEnvironment  # noqa: PLC0415
        from ..models.onboarding_cursor import OnboardingCursor  # noqa: PLC0415
        from ..models.onboarding_developers import OnboardingDevelopers  # noqa: PLC0415
        from ..models.onboarding_draft_state import OnboardingDraftState  # noqa: PLC0415
        from ..models.onboarding_environment_draft import OnboardingEnvironmentDraft  # noqa: PLC0415
        from ..models.onboarding_model_step import OnboardingModelStep  # noqa: PLC0415
        from ..models.onboarding_next_step import OnboardingNextStep  # noqa: PLC0415
        from ..models.onboarding_rung import OnboardingRung  # noqa: PLC0415
        from ..models.requested_coverage import RequestedCoverage  # noqa: PLC0415
        from ..models.setup_gap import SetupGap  # noqa: PLC0415
        from ..models.setup_rail_step import SetupRailStep  # noqa: PLC0415
        from ..models.setup_status_document import SetupStatusDocument  # noqa: PLC0415
        from ..models.stopped_first_review import StoppedFirstReview  # noqa: PLC0415

        d = dict(src_dict)
        activation_complete = d.pop("activation_complete")

        blockers = []
        _blockers = d.pop("blockers")
        for blockers_item_data in _blockers:
            blockers_item = Blocker.from_dict(blockers_item_data)

            blockers.append(blockers_item)

        can_finish = d.pop("can_finish")

        code_review = CodeLanePolicy(d.pop("code_review"))

        configuration_complete = d.pop("configuration_complete")

        configured_environment_states = []
        _configured_environment_states = d.pop("configured_environment_states")
        for configured_environment_states_item_data in _configured_environment_states:
            configured_environment_states_item = OnboardingConfiguredEnvironment.from_dict(
                configured_environment_states_item_data
            )

            configured_environment_states.append(configured_environment_states_item)

        console_url = d.pop("console_url")

        cursor = OnboardingCursor.from_dict(d.pop("cursor"))

        developers = OnboardingDevelopers.from_dict(d.pop("developers"))

        draft_states = []
        _draft_states = d.pop("draft_states")
        for draft_states_item_data in _draft_states:
            draft_states_item = OnboardingDraftState.from_dict(draft_states_item_data)

            draft_states.append(draft_states_item)

        enrollments = []
        _enrollments = d.pop("enrollments")
        for enrollments_item_data in _enrollments:
            enrollments_item = Enrollment.from_dict(enrollments_item_data)

            enrollments.append(enrollments_item)

        first_pull_request_review_complete = d.pop("first_pull_request_review_complete")

        first_review_candidates = []
        _first_review_candidates = d.pop("first_review_candidates")
        for first_review_candidates_item_data in _first_review_candidates:
            first_review_candidates_item = FirstReviewCandidate2.from_dict(
                first_review_candidates_item_data
            )

            first_review_candidates.append(first_review_candidates_item)

        gaps = []
        _gaps = d.pop("gaps")
        for gaps_item_data in _gaps:
            gaps_item = SetupGap.from_dict(gaps_item_data)

            gaps.append(gaps_item)

        requested_coverage = []
        _requested_coverage = d.pop("requested_coverage")
        for requested_coverage_item_data in _requested_coverage:
            requested_coverage_item = RequestedCoverage.from_dict(requested_coverage_item_data)

            requested_coverage.append(requested_coverage_item)

        revision = d.pop("revision")

        rungs = []
        _rungs = d.pop("rungs")
        for rungs_item_data in _rungs:
            rungs_item = OnboardingRung.from_dict(rungs_item_data)

            rungs.append(rungs_item)

        step_url = d.pop("step_url")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = SetupRailStep.from_dict(steps_item_data)

            steps.append(steps_item)

        def _parse_configuration_finished_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                configuration_finished_at_type_0 = datetime.datetime.fromisoformat(data)

                return configuration_finished_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        configuration_finished_at = _parse_configuration_finished_at(
            d.pop("configuration_finished_at", UNSET)
        )

        def _parse_confirmed_first_deployment(
            data: object,
        ) -> None | OnboardingConfiguredEnvironment | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                confirmed_first_deployment_type_0 = OnboardingConfiguredEnvironment.from_dict(data)

                return confirmed_first_deployment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingConfiguredEnvironment | Unset, data)

        confirmed_first_deployment = _parse_confirmed_first_deployment(
            d.pop("confirmed_first_deployment", UNSET)
        )

        _deferred_repository_ids = d.pop("deferred_repository_ids", UNSET)
        deferred_repository_ids: list[UUID] | Unset = UNSET
        if _deferred_repository_ids is not UNSET:
            deferred_repository_ids = []
            for deferred_repository_ids_item_data in _deferred_repository_ids:
                deferred_repository_ids_item = UUID(deferred_repository_ids_item_data)

                deferred_repository_ids.append(deferred_repository_ids_item)

        deployments_only_reviews = d.pop("deployments_only_reviews", UNSET)

        _draft_revisions = d.pop("draft_revisions", UNSET)
        draft_revisions: DelegatedSetupStatusDraftRevisions | Unset
        if isinstance(_draft_revisions, Unset):
            draft_revisions = UNSET
        else:
            draft_revisions = DelegatedSetupStatusDraftRevisions.from_dict(_draft_revisions)

        _drafts = d.pop("drafts", UNSET)
        drafts: list[OnboardingEnvironmentDraft] | Unset = UNSET
        if _drafts is not UNSET:
            drafts = []
            for drafts_item_data in _drafts:
                drafts_item = OnboardingEnvironmentDraft.from_dict(drafts_item_data)

                drafts.append(drafts_item)

        def _parse_environment_evidence(
            data: object,
        ) -> list[EnvironmentEvidenceReadiness] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                environment_evidence_type_0 = []
                _environment_evidence_type_0 = data
                for environment_evidence_type_0_item_data in _environment_evidence_type_0:
                    environment_evidence_type_0_item = EnvironmentEvidenceReadiness.from_dict(
                        environment_evidence_type_0_item_data
                    )

                    environment_evidence_type_0.append(environment_evidence_type_0_item)

                return environment_evidence_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EnvironmentEvidenceReadiness] | None | Unset, data)

        environment_evidence = _parse_environment_evidence(d.pop("environment_evidence", UNSET))

        first_review_closed_only = d.pop("first_review_closed_only", UNSET)

        def _parse_github_installation_settings_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_installation_settings_url = _parse_github_installation_settings_url(
            d.pop("github_installation_settings_url", UNSET)
        )

        def _parse_github_repository_access_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        github_repository_access_url = _parse_github_repository_access_url(
            d.pop("github_repository_access_url", UNSET)
        )

        def _parse_gitlab_connection(data: object) -> GitlabConnection | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gitlab_connection_type_0 = GitlabConnection(data)

                return gitlab_connection_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GitlabConnection | None | Unset, data)

        gitlab_connection = _parse_gitlab_connection(d.pop("gitlab_connection", UNSET))

        def _parse_model(data: object) -> None | OnboardingModelStep | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                model_type_0 = OnboardingModelStep.from_dict(data)

                return model_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingModelStep | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_next_step(data: object) -> None | OnboardingNextStep | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_step_type_0 = OnboardingNextStep.from_dict(data)

                return next_step_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OnboardingNextStep | Unset, data)

        next_step = _parse_next_step(d.pop("next_step", UNSET))

        onboarding_session_available = d.pop("onboarding_session_available", UNSET)

        def _parse_refresh_after_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        refresh_after_ms = _parse_refresh_after_ms(d.pop("refresh_after_ms", UNSET))

        def _parse_saved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                saved_at_type_0 = datetime.datetime.fromisoformat(data)

                return saved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        saved_at = _parse_saved_at(d.pop("saved_at", UNSET))

        _selected_repository_ids = d.pop("selected_repository_ids", UNSET)
        selected_repository_ids: list[UUID] | Unset = UNSET
        if _selected_repository_ids is not UNSET:
            selected_repository_ids = []
            for selected_repository_ids_item_data in _selected_repository_ids:
                selected_repository_ids_item = UUID(selected_repository_ids_item_data)

                selected_repository_ids.append(selected_repository_ids_item)

        setup_prompt = d.pop("setup_prompt", UNSET)

        def _parse_stopped_first_review(data: object) -> None | StoppedFirstReview | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stopped_first_review_type_0 = StoppedFirstReview.from_dict(data)

                return stopped_first_review_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StoppedFirstReview | Unset, data)

        stopped_first_review = _parse_stopped_first_review(d.pop("stopped_first_review", UNSET))

        _requested_review = d.pop("requested_review", UNSET)
        requested_review: CodeLanePolicy | Unset
        if isinstance(_requested_review, Unset):
            requested_review = UNSET
        else:
            requested_review = CodeLanePolicy(_requested_review)

        def _parse_finished_as(
            data: object,
        ) -> (
            Literal["aws_inventory_declined"]
            | Literal["cloud_later"]
            | Literal["deployments_only"]
            | Literal["mixed_hosting"]
            | Literal["supported_cloud"]
            | Literal["unsupported_host_or_none"]
            | None
            | Unset
        ):
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "supported_cloud"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_0 = cast(Literal["supported_cloud"], data)
                if componentsschemas_setup_finished_as_type_0 != "supported_cloud":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_0 must match const 'supported_cloud', got '{componentsschemas_setup_finished_as_type_0}'"
                    )
                return componentsschemas_setup_finished_as_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "aws_inventory_declined"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_1 = cast(
                    Literal["aws_inventory_declined"], data
                )
                if componentsschemas_setup_finished_as_type_1 != "aws_inventory_declined":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_1 must match const 'aws_inventory_declined', got '{componentsschemas_setup_finished_as_type_1}'"
                    )
                return componentsschemas_setup_finished_as_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "mixed_hosting"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_2 = cast(Literal["mixed_hosting"], data)
                if componentsschemas_setup_finished_as_type_2 != "mixed_hosting":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_2 must match const 'mixed_hosting', got '{componentsschemas_setup_finished_as_type_2}'"
                    )
                return componentsschemas_setup_finished_as_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "unsupported_host_or_none"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_3 = cast(
                    Literal["unsupported_host_or_none"], data
                )
                if componentsschemas_setup_finished_as_type_3 != "unsupported_host_or_none":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_3 must match const 'unsupported_host_or_none', got '{componentsschemas_setup_finished_as_type_3}'"
                    )
                return componentsschemas_setup_finished_as_type_3
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "cloud_later"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_4 = cast(Literal["cloud_later"], data)
                if componentsschemas_setup_finished_as_type_4 != "cloud_later":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_4 must match const 'cloud_later', got '{componentsschemas_setup_finished_as_type_4}'"
                    )
                return componentsschemas_setup_finished_as_type_4
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "deployments_only"):
                    raise TypeError()
                componentsschemas_setup_finished_as_type_5 = cast(Literal["deployments_only"], data)
                if componentsschemas_setup_finished_as_type_5 != "deployments_only":
                    raise ValueError(
                        f"/components/schemas/SetupFinishedAs_type_5 must match const 'deployments_only', got '{componentsschemas_setup_finished_as_type_5}'"
                    )
                return componentsschemas_setup_finished_as_type_5
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["aws_inventory_declined"]
                | Literal["cloud_later"]
                | Literal["deployments_only"]
                | Literal["mixed_hosting"]
                | Literal["supported_cloud"]
                | Literal["unsupported_host_or_none"]
                | None
                | Unset,
                data,
            )

        finished_as = _parse_finished_as(d.pop("finished_as", UNSET))

        def _parse_setup(data: object) -> None | SetupStatusDocument | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                setup_type_0 = SetupStatusDocument.from_dict(data)

                return setup_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SetupStatusDocument | Unset, data)

        setup = _parse_setup(d.pop("setup", UNSET))

        delegated_setup_status = cls(
            activation_complete=activation_complete,
            blockers=blockers,
            can_finish=can_finish,
            code_review=code_review,
            configuration_complete=configuration_complete,
            configured_environment_states=configured_environment_states,
            console_url=console_url,
            cursor=cursor,
            developers=developers,
            draft_states=draft_states,
            enrollments=enrollments,
            first_pull_request_review_complete=first_pull_request_review_complete,
            first_review_candidates=first_review_candidates,
            gaps=gaps,
            requested_coverage=requested_coverage,
            revision=revision,
            rungs=rungs,
            step_url=step_url,
            steps=steps,
            configuration_finished_at=configuration_finished_at,
            confirmed_first_deployment=confirmed_first_deployment,
            deferred_repository_ids=deferred_repository_ids,
            deployments_only_reviews=deployments_only_reviews,
            draft_revisions=draft_revisions,
            drafts=drafts,
            environment_evidence=environment_evidence,
            first_review_closed_only=first_review_closed_only,
            github_installation_settings_url=github_installation_settings_url,
            github_repository_access_url=github_repository_access_url,
            gitlab_connection=gitlab_connection,
            model=model,
            next_step=next_step,
            onboarding_session_available=onboarding_session_available,
            refresh_after_ms=refresh_after_ms,
            saved_at=saved_at,
            selected_repository_ids=selected_repository_ids,
            setup_prompt=setup_prompt,
            stopped_first_review=stopped_first_review,
            requested_review=requested_review,
            finished_as=finished_as,
            setup=setup,
        )

        delegated_setup_status.additional_properties = d
        return delegated_setup_status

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
