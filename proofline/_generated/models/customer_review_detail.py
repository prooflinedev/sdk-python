from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.incomplete_cause_type_0 import IncompleteCauseType0
from ..models.model_budget_bound import ModelBudgetBound
from ..models.patch_trigger_source import PatchTriggerSource
from ..models.questions_unavailable_reason import QuestionsUnavailableReason
from ..models.review_posture import ReviewPosture
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.actor_view import ActorView
    from ..models.change_diagram_view import ChangeDiagramView
    from ..models.change_summary import ChangeSummary
    from ..models.customer_assessment import CustomerAssessment
    from ..models.customer_code_assessment import CustomerCodeAssessment
    from ..models.deep_review_escalation import DeepReviewEscalation
    from ..models.environment_check import EnvironmentCheck
    from ..models.linked_issue_capture import LinkedIssueCapture
    from ..models.local_reverification import LocalReverification
    from ..models.open_items_view import OpenItemsView
    from ..models.provider_wait import ProviderWait
    from ..models.pull_request_merge_gate import PullRequestMergeGate
    from ..models.recorded_comment_guidance import RecordedCommentGuidance
    from ..models.refresh_view import RefreshView
    from ..models.related_review import RelatedReview
    from ..models.review_actions import ReviewActions
    from ..models.review_cost_funding import ReviewCostFunding
    from ..models.review_diff_stats import ReviewDiffStats
    from ..models.review_investigation_finding import ReviewInvestigationFinding
    from ..models.review_open_items import ReviewOpenItems
    from ..models.run_progress import RunProgress
    from ..models.subject_view import SubjectView
    from ..models.submitted_review import SubmittedReview
    from ..models.walkthrough_view import WalkthroughView


T = TypeVar("T", bound="CustomerReviewDetail")


@_attrs_define
class CustomerReviewDetail:
    """
    Attributes:
        actions (ReviewActions):
        assessment_count (int): How many environment checks this review has.
        assessments (list[CustomerAssessment]): The environment checks this review recorded.
        created_at (datetime.datetime): When the review was created.
        environment_display_names (list[str]): Display names of this review's assessed environments, not current
            repository links.
        finding_count (int): How many findings this review's assessments recorded, across all of
             them, with the supported findings its environment checks published.
        id (UUID): Unique identifier of this review run. Match this value between the summary and run detail,
             including when the same commit was reviewed more than once.
        kind (str): `PULL_REQUEST` for a GitHub pull request or GitLab merge request,
             `DEPLOYMENT`, `PATCH`, a review of local changes
             sent as a patch, `COMMIT`, a review of pushed commits, `FILES`,
             complete selected files at one pushed commit, `MERGE_GROUP`, the
             commit GitHub's merge queue built for a group of pull requests, or
             `REVISION_SCAN`, a whole-repository review of one captured commit.
        public_key (str): The review's stable public address: `rev_` followed by its identifier without hyphens.
        publication (str): Publication status for the pull request or merge request. Values are `PUBLISHED`,
             `WITHHELD`, `PUBLICATION_REQUESTED` and `PUBLICATION_REFUSED`.
             A private first review of a closed GitLab merge request stays `WITHHELD`.
        related_reviews (list[RelatedReview]): Other visible runs for this pull request or merge request and reviews
            linked by supersession
             or rerun.
        status (str): The review's lifecycle status: `PENDING`, `RUNNING`, `COMPLETED`, `INCOMPLETE`, `FAILED`,
            `SUPERSEDED`, `STOPPED` or `EXCLUDED`.
        stoppable (bool): Whether the stop action applies: the review is `PENDING` or `RUNNING`
             and decides no deployment gate. It says nothing about the caller's
             permission.
        subjects (list[SubjectView]): What this review covers: the revision under review and any companion
             repositories, workflow runs, artifacts or deployments.
        trigger_origin (str): Who asked for this review: `AUTOMATIC`, `COMMAND`, `RERUN`, `MANUAL`,
             or `UNKNOWN` for a trigger key this build does not recognise.
        audit_mode (None | str | Unset): The whole-repository review's mode, `CODE_ONLY` or `INFRASTRUCTURE_AWARE`,
             when this whole-repository review writes a report. Its findings
             are in that report, not in `finding_count` or the review's assessments.
             Null for every other review.
        base_branch_commit_sha (None | str | Unset): GitHub base branch tip at the trigger or the GitLab diff version's
            target commit
             (`start_sha`). It can differ from the merge base in `base_commit_sha`.
        base_commit_sha (None | str | Unset): Base revision of the comparison. For a pull request or merge request this
            is the merge base.
             Null until pinned and for a first deployment.
        base_commit_url (None | str | Unset): Link to `base_commit_sha` on the recorded GitHub or GitLab host. Null when
            the commit cannot
             be linked.
        base_ref (None | str | Unset): Last recorded GitHub pull request base branch name or GitLab merge request target
            branch
             name. Null if Proofline has no record of the change or its target branch. When pinned,
             `base_branch_commit_sha` identifies the target tip and `base_commit_sha` the merge base.
        change_diagram (ChangeDiagramView | None | Unset): The change-level diagram: the changed call path from the
            pinned code
             index. A diagram recorded by the check evaluator Proofline retired on
             2026-11-05 can also show the environment relations it returned.
             Absent when the review recorded none.
        change_summary (ChangeSummary | None | Unset): What the change does and which files the review read at which
            depth
             (§55). Null until the review's publication records it, and for a
             review that is not of a pull request. Generated text has current
             credentials and recorded protected values withheld; missing or expired
             provenance withholds the generated text whole.
        check_run_url (None | str | Unset): The GitHub check run Proofline published for this review. Null when
             none was published.
        code_assessment (CustomerCodeAssessment | None | Unset): The code assessment this review recorded, apart from
            its environment
             checks. Null when the review recorded none. It never completes an
             environment check, and no environment count includes its findings.
        compare_url (None | str | Unset): The recorded source host's comparison of the base and head
             commits. Null unless both are exact pinned commits and the repository is
             known, and for a patch review, whose head the provider does not have.
        completed_at (datetime.datetime | None | Unset): When the review reached a terminal status. Absent while it is
            still pending or running.
        cost_funding (None | ReviewCostFunding | Unset): What paid for `cost_microcredits`, read from each debit's own
            funding
             records, and the own-key equivalent beside it. Present exactly when
             `cost_microcredits` is.
        cost_microcredits (int | None | Unset): The credits charged for this run so far, in microcredits. The total
             includes charges covered by the plan, Proofline-hosted trial funding,
             and the organization's shared credit balance.
             Null for a caller who is not a member of the organization.
        counted_incomplete_causes (list[IncompleteCauseType0 | Literal['CHANGED_LINES_UNREAD'] |
            Literal['GITHUB_REFUSED'] | Literal['OUT_OF_CREDITS'] | Literal['SPEND_LIMIT_REACHED'] | Literal['UNKNOWN'] |
            str] | Unset): `incomplete_causes` as the Inbox and the reviews `cause:` search
             count them: `OUT_OF_CREDITS` or `SPEND_LIMIT_REACHED` in place of the
             `NOT_CONFIGURED` an assessment records when credits or a monthly spend
             limit refused it, and `GITHUB_REFUSED` or `CHANGED_LINES_UNREAD` in
             place of the `EVIDENCE_UNAVAILABLE` a code assessment records when
             GitHub refused its source read or it left changed lines unread.
             Present exactly when
             `incomplete_causes` is.
        current_head_commit_sha (None | str | Unset): Latest recorded head of the pull request or merge request. It can
            differ from the reviewed
             `head_commit_sha`. Null without a current change record.
        deep_review_escalation (DeepReviewEscalation | None | Unset): Automatic Deep Review outcome for this exact
            pinned comparison. Absent
             when no sensitive-path evaluation receipt was recorded.
        diff_stats (None | ReviewDiffStats | Unset): Line totals from this run's pinned comparison. Null until recorded,
            or
             when the provider's changed-file list was incomplete.
        environments (list[EnvironmentCheck] | Unset): For a pull-request review, each environment its repository linked
             when the review was created and each environment it assessed, with
             whether the review checked it and why not. Absent for any other
             review, and when the repository links no environment.
        fix_generation_enabled (bool | Unset): Whether fix generation is configured for this deployment and
            organization.
             Write authorization is checked again when a fix is requested.
        head_commit_sha (None | str | Unset): The head commit this review is pinned to. For a patch review, the
             revision ID Proofline derives from its base commit and patch digest,
             which is not a commit. Absent when the review recorded none.
        head_commit_url (None | str | Unset): Link to the exact reviewed commit on the recorded host, even if the branch
            has moved. Null
             for a patch or when the commit cannot be linked.
        head_ref (None | str | Unset): Last recorded GitHub pull request head branch name or GitLab merge request source
            branch
             name. Null if Proofline has no record of the change or its source branch. The branch can
             move after the review. `head_commit_sha` identifies the reviewed commit.
        incomplete_causes (list[IncompleteCauseType0 | Literal['UNKNOWN'] | str] | Unset): Why an `INCOMPLETE` review
            ended incomplete, as its incomplete
             assessments recorded it, in name order. `UNKNOWN` alone when none
             recorded a cause. Absent for every other status, and on reads other
             than the reviews list and a single review.
        investigation_findings (list[ReviewInvestigationFinding] | Unset): The supported findings of each environment
            investigation this review
             published, by assessment in recorded order, including those the
             pull-request Check left off its list. Absent when there are none.
        is_deep_review (bool | Unset): Present and true when this run is a Deep Review: it ran at the
             `DEEP` posture, or a person's `deep` command, the review policy or a
             change class such as a migration held it at Deep.
        linked_issues (LinkedIssueCapture | None | Unset): What this review's linked-issue receipt recorded, read from
            the
             receipt and never from current settings, so a later allowlist change
             does not alter it. Null when the review kept no receipt: a kind that
             reads no linked issues, a run that has not prepared its context yet,
             a run that predates receipts, or a receipt that does not decode. Null
             never means that no issue was captured.
        local_reverifications (list[LocalReverification] | Unset): The findings named in `verify_finding_ids`, one per
            series. A patch
             review runs no assessment, so each outcome is `PENDING` and then
             `NOT_VERIFIED`. For a kept check, `stored_check` gives its command
             and last result. Absent without `verify_finding_ids`.
        merge_gate (None | PullRequestMergeGate | Unset): The deterministic policy for this exact repository/head, when
            opted in.
             Its captured review owner and GitHub bypass remain separate history.
        merge_group_pull_request_numbers (list[int] | Unset): For a `MERGE_GROUP` review, the pull requests GitHub
            queued in the
             group, in number order. Absent for every other kind, and until
             Proofline has read the group's members.
        open_items (None | OpenItemsView | Unset): What Proofline still has open for the reviewed head, counted from the
             current finding decisions. Absent while the review is `PENDING` or
             `RUNNING`, and for a whole-repository review, whose findings are in
             its report.
        open_items_observation (None | ReviewOpenItems | Unset): Dated PR counts with head, evaluated-scope and bounded
            thread proof.
             Absent when that observation is unavailable; scalar counts remain separate.
        provider_wait (None | ProviderWait | Unset): What holds the review now: GitHub's rate limit, and when it resets.
             Null unless one of the review's runs waits for it, and once the run
             continues.
        publication_detail (None | str | Unset): Why a refused publication did not reach the change and how to change
             that. Always present when `publication` is `PUBLICATION_REFUSED`, null
             otherwise.
        pull_request_author_avatar_url (None | str | Unset): Avatar URL from the GitHub pull request record. Null for
            GitLab and when GitHub supplied no
             avatar. Use the returned URL because a login-derived URL may not work for bots or enterprise
             hosts.
        pull_request_author_github_user_id (int | None | Unset): Stable GitHub user ID of the author. Null for GitLab
            and when GitHub identified no author.
        pull_request_author_login (None | str | Unset): Recorded login of the change author. It can be missing or out of
            date after a rename. The
             person who requested the run can be different.
        pull_request_author_name (None | str | Unset): Author's display name when known. Fall back to the recorded login
            if available. Neither
             value identifies an account.
        pull_request_author_url (None | str | Unset): Author's profile on the recorded host. GitLab uses the author's
            user ID on that host, even
             after a rename. GitHub uses the login. Null when the required account or link is
             unavailable.
        pull_request_draft (bool | None | Unset): Whether the provider last reported a draft pull request or merge
            request. An open draft
             still has state `OPEN`. Null when draft status is unknown.
        pull_request_number (int | None | Unset): GitHub pull request number or GitLab merge request IID within the
            target project. Pair it
             with `repository_id`. Null for unnumbered reviews, including private first reviews of closed
             GitLab merge requests.
        pull_request_state (None | str | Unset): Latest recorded pull request or merge request state, `OPEN`, `CLOSED`
            or `MERGED`. Null
             without a current change record.
        pull_request_title (None | str | Unset): Current GitHub pull request or GitLab merge request title, masked for
            display.
             Null when unavailable. The title can change after review. Render as untrusted text, never markup.
        pull_request_url (None | str | Unset): GitHub pull request link. Null for GitLab or when no GitHub link is
            available. Use
             `change_url` for either provider.
        questions_unavailable_reason (None | QuestionsUnavailableReason | Unset): Why Proofline answers no question
            about this run: `FORK_PULL_REQUEST`
             when the pull request is recorded as coming from a fork, whose
             conversations the fork policy excludes whatever the run. Absent
             otherwise, which does not mean a question will be answered: each one
             is still checked for access and retained evidence.
        refresh (None | RefreshView | Unset): How this review decided what it reviews after a push or a full-review
             request. Absent for a review that refreshes nothing, and while a
             refresh has not decided yet.
        repository_full_name (None | str | Unset): GitHub `owner/name` or the GitLab project's full path including any
            subgroups. Null without
             a repository.
        repository_id (None | Unset | UUID): Proofline's identifier for the repository or GitLab project. Null when the
            review names no
             repository.
        repository_name (None | str | Unset): Repository or GitLab project name without the namespace. Null without a
            repository.
        repository_url (None | str | Unset): Repository or project link on its recorded host, including self-managed
            GitLab. Null when no
             web destination is available.
        requested_by (ActorView | None | Unset): Who asked for this review, for the reviews a person asked for: the
             run-now button, a rerun, a pull request `review` command, or local
             changes and pushed commits sent from the CLI or an editor. Absent on
             automatic reviews, and on reviews recorded before requesters were.
        review_comment_url (None | str | Unset): Link to the pull request review Proofline submitted on GitHub. Null for
            GitLab or when no
             GitHub review link is available.
        review_cost_microcredits (int | None | Unset): The review's share of the total, excluding the separately billed
             walkthrough for a pull request or GitLab merge request. Visible to
             the same callers as the total.
        review_retracted_at (datetime.datetime | None | Unset): When a submitted pull request review was marked
            retracted, a marker
             only older versions set. Null otherwise.
        run_number (int | None | Unset): One-based run number for this pull request or merge request in its repository.
             A rerun gets a new number. Null for an unnumbered review.
        run_progress (None | RunProgress | Unset): Where an unfinished review's runs stand: running, queued for a
            worker,
             waiting for a scheduled step, or due again after an attempt that did
             not finish. Null once the review has ended.
        stopped_at (datetime.datetime | None | Unset): When the review was stopped. Null unless it was stopped.
        stopped_by (ActorView | None | Unset): Who stopped this review, for a `STOPPED` review whose stop recorded its
             actor. Null otherwise.
        stopped_from (None | str | Unset): Where the review was stopped: `PROOFLINE` or `PULL_REQUEST`. Null unless
             the stop recorded it.
        submitted_reviews (list[SubmittedReview] | Unset): Every distinct review Proofline submitted on the GitHub pull
            request for this
             run, including the early code publisher's, oldest first. Absent when it
             submitted none.
        superseded_by_review_id (None | Unset | UUID): The newer review that superseded this one. Null when none did or
            the
             caller cannot see it.
        trigger_source (None | PatchTriggerSource | Unset): The git hook that asked for this patch review:
            `HOOK_PRE_COMMIT` or
             `HOOK_PRE_PUSH`. Null for any other review, and for a patch review
             requested without naming a hook.
        walkthrough (None | Unset | WalkthroughView): The reviewed head's changed files grouped for reading, with a line
             per file. These are not the walkthrough's parts: `has_walkthrough`
             says whether the review has a walkthrough, and `get_walkthrough`
             reads its parts. Absent until the groups are stored, and for a review
             that has none.
        change_url (None | str | Unset): Link to the pull request or merge request on the recorded host. Use this link
            for either
             provider. Null when the review has no linkable change.
        source_provider (None | str | Unset): Source provider of the repository. For `PULL_REQUEST`, `github` means a
            pull request and
             `gitlab` a merge request. Legacy GitHub repositories report `github`. Null without a
             recorded repository.
        model_budget_bounds (list[ModelBudgetBound] | Unset): The distinct bounds the review's `MODEL_BUDGET_EXHAUSTED`
            causes
             recorded, in name order: who controls the model limit that stopped
             it. Absent when it counts no such cause or none recorded a bound; no
             bound is inferred from status prose.
        review_posture (None | ReviewPosture | Unset): The depth the run's code assessment recorded on its allocation:
            Standard
             (`STANDARD`) or Deep (`DEEP`). `QUICK` is a legacy recorded value.
             If the run allocated more than once, this field reports the deepest
             recorded depth. An Ultra Deep run reports `DEEP`.
             Absent when the run recorded no allocation, such as a run that has
             not allocated yet or one without a code assessment.
        comment_guidance (list[RecordedCommentGuidance] | Unset): Comments the code assessment received as candidate
            guidance, in order
             of receipt. Each available source links to the GitHub comment or
             GitLab merge request note on the recorded host. A citation does not
             establish that the comment informed a finding.
             Absent when the code assessment recorded none.
        environment_coverage (Literal['CHECKED'] | Literal['NOT_CHECKED'] | Literal['UNKNOWN'] | None | Unset): Review-
            wide environment coverage, from the review's recorded selection
             and qualified customer-visible environment checks. Older servers may omit it.
        line_counts (None | ReviewDiffStats | Unset): Line totals from the listed review's complete pinned comparison.
        canonical_run_address_matches (bool | None | Unset): Whether the review's numbered run address
            (`repository_name`,
             `pull_request_number` and `run_number`) names this review, as the run
             read resolves it. A client that read the review by its identifier can
             then open the run's address without reading the run to compare. False
             when the address names another review, several or none. Null on every
             read but the one by review identifier, and for a review with no
             numbered run address.
        has_step_walkthrough (bool | None | Unset): Whether this pull request or GitLab merge request review recorded a
             walkthrough attempt at the reviewed head. This includes requested
             walkthroughs and attempts during the review, even if neither produced
             a walkthrough. Use `has_walkthrough` to check whether one is stored.
        has_walkthrough (bool | None | Unset): Whether this pull request or GitLab merge request has a walkthrough
             stored at the reviewed head. `get_walkthrough` reads both requested
             walkthroughs and those written during the review. Absent for other
             review kinds.
        source_provider_host (None | str | Unset): Host the repository is recorded on: `github.com`, a GitHub Enterprise
            Server host or a
             GitLab host. Pair it with `source_provider` for provider wording and links. Null when no
             host is recorded.
        gitlab_overview_url (None | str | Unset): The final overview note on GitLab, when Proofline confirmed one for
            this run.
    """

    actions: ReviewActions
    assessment_count: int
    assessments: list[CustomerAssessment]
    created_at: datetime.datetime
    environment_display_names: list[str]
    finding_count: int
    id: UUID
    kind: str
    public_key: str
    publication: str
    related_reviews: list[RelatedReview]
    status: str
    stoppable: bool
    subjects: list[SubjectView]
    trigger_origin: str
    audit_mode: None | str | Unset = UNSET
    base_branch_commit_sha: None | str | Unset = UNSET
    base_commit_sha: None | str | Unset = UNSET
    base_commit_url: None | str | Unset = UNSET
    base_ref: None | str | Unset = UNSET
    change_diagram: ChangeDiagramView | None | Unset = UNSET
    change_summary: ChangeSummary | None | Unset = UNSET
    check_run_url: None | str | Unset = UNSET
    code_assessment: CustomerCodeAssessment | None | Unset = UNSET
    compare_url: None | str | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    cost_funding: None | ReviewCostFunding | Unset = UNSET
    cost_microcredits: int | None | Unset = UNSET
    counted_incomplete_causes: (
        list[
            IncompleteCauseType0
            | Literal["CHANGED_LINES_UNREAD"]
            | Literal["GITHUB_REFUSED"]
            | Literal["OUT_OF_CREDITS"]
            | Literal["SPEND_LIMIT_REACHED"]
            | Literal["UNKNOWN"]
            | str
        ]
        | Unset
    ) = UNSET
    current_head_commit_sha: None | str | Unset = UNSET
    deep_review_escalation: DeepReviewEscalation | None | Unset = UNSET
    diff_stats: None | ReviewDiffStats | Unset = UNSET
    environments: list[EnvironmentCheck] | Unset = UNSET
    fix_generation_enabled: bool | Unset = UNSET
    head_commit_sha: None | str | Unset = UNSET
    head_commit_url: None | str | Unset = UNSET
    head_ref: None | str | Unset = UNSET
    incomplete_causes: list[IncompleteCauseType0 | Literal["UNKNOWN"] | str] | Unset = UNSET
    investigation_findings: list[ReviewInvestigationFinding] | Unset = UNSET
    is_deep_review: bool | Unset = UNSET
    linked_issues: LinkedIssueCapture | None | Unset = UNSET
    local_reverifications: list[LocalReverification] | Unset = UNSET
    merge_gate: None | PullRequestMergeGate | Unset = UNSET
    merge_group_pull_request_numbers: list[int] | Unset = UNSET
    open_items: None | OpenItemsView | Unset = UNSET
    open_items_observation: None | ReviewOpenItems | Unset = UNSET
    provider_wait: None | ProviderWait | Unset = UNSET
    publication_detail: None | str | Unset = UNSET
    pull_request_author_avatar_url: None | str | Unset = UNSET
    pull_request_author_github_user_id: int | None | Unset = UNSET
    pull_request_author_login: None | str | Unset = UNSET
    pull_request_author_name: None | str | Unset = UNSET
    pull_request_author_url: None | str | Unset = UNSET
    pull_request_draft: bool | None | Unset = UNSET
    pull_request_number: int | None | Unset = UNSET
    pull_request_state: None | str | Unset = UNSET
    pull_request_title: None | str | Unset = UNSET
    pull_request_url: None | str | Unset = UNSET
    questions_unavailable_reason: None | QuestionsUnavailableReason | Unset = UNSET
    refresh: None | RefreshView | Unset = UNSET
    repository_full_name: None | str | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    repository_name: None | str | Unset = UNSET
    repository_url: None | str | Unset = UNSET
    requested_by: ActorView | None | Unset = UNSET
    review_comment_url: None | str | Unset = UNSET
    review_cost_microcredits: int | None | Unset = UNSET
    review_retracted_at: datetime.datetime | None | Unset = UNSET
    run_number: int | None | Unset = UNSET
    run_progress: None | RunProgress | Unset = UNSET
    stopped_at: datetime.datetime | None | Unset = UNSET
    stopped_by: ActorView | None | Unset = UNSET
    stopped_from: None | str | Unset = UNSET
    submitted_reviews: list[SubmittedReview] | Unset = UNSET
    superseded_by_review_id: None | Unset | UUID = UNSET
    trigger_source: None | PatchTriggerSource | Unset = UNSET
    walkthrough: None | Unset | WalkthroughView = UNSET
    change_url: None | str | Unset = UNSET
    source_provider: None | str | Unset = UNSET
    model_budget_bounds: list[ModelBudgetBound] | Unset = UNSET
    review_posture: None | ReviewPosture | Unset = UNSET
    comment_guidance: list[RecordedCommentGuidance] | Unset = UNSET
    environment_coverage: (
        Literal["CHECKED"] | Literal["NOT_CHECKED"] | Literal["UNKNOWN"] | None | Unset
    ) = UNSET
    line_counts: None | ReviewDiffStats | Unset = UNSET
    canonical_run_address_matches: bool | None | Unset = UNSET
    has_step_walkthrough: bool | None | Unset = UNSET
    has_walkthrough: bool | None | Unset = UNSET
    source_provider_host: None | str | Unset = UNSET
    gitlab_overview_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.actor_view import ActorView  # noqa: PLC0415
        from ..models.change_diagram_view import ChangeDiagramView  # noqa: PLC0415
        from ..models.change_summary import ChangeSummary  # noqa: PLC0415
        from ..models.customer_code_assessment import CustomerCodeAssessment  # noqa: PLC0415
        from ..models.deep_review_escalation import DeepReviewEscalation  # noqa: PLC0415
        from ..models.linked_issue_capture import LinkedIssueCapture  # noqa: PLC0415
        from ..models.open_items_view import OpenItemsView  # noqa: PLC0415
        from ..models.provider_wait import ProviderWait  # noqa: PLC0415
        from ..models.pull_request_merge_gate import PullRequestMergeGate  # noqa: PLC0415
        from ..models.refresh_view import RefreshView  # noqa: PLC0415
        from ..models.review_cost_funding import ReviewCostFunding  # noqa: PLC0415
        from ..models.review_diff_stats import ReviewDiffStats  # noqa: PLC0415
        from ..models.review_open_items import ReviewOpenItems  # noqa: PLC0415
        from ..models.run_progress import RunProgress  # noqa: PLC0415
        from ..models.walkthrough_view import WalkthroughView  # noqa: PLC0415

        actions = self.actions.to_dict()

        assessment_count = self.assessment_count

        assessments = []
        for assessments_item_data in self.assessments:
            assessments_item = assessments_item_data.to_dict()
            assessments.append(assessments_item)

        created_at = self.created_at.isoformat()

        environment_display_names = self.environment_display_names

        finding_count = self.finding_count

        id = str(self.id)

        kind = self.kind

        public_key = self.public_key

        publication = self.publication

        related_reviews = []
        for related_reviews_item_data in self.related_reviews:
            related_reviews_item = related_reviews_item_data.to_dict()
            related_reviews.append(related_reviews_item)

        status = self.status

        stoppable = self.stoppable

        subjects = []
        for subjects_item_data in self.subjects:
            subjects_item = subjects_item_data.to_dict()
            subjects.append(subjects_item)

        trigger_origin = self.trigger_origin

        audit_mode: None | str | Unset
        if isinstance(self.audit_mode, Unset):
            audit_mode = UNSET
        else:
            audit_mode = self.audit_mode

        base_branch_commit_sha: None | str | Unset
        if isinstance(self.base_branch_commit_sha, Unset):
            base_branch_commit_sha = UNSET
        else:
            base_branch_commit_sha = self.base_branch_commit_sha

        base_commit_sha: None | str | Unset
        if isinstance(self.base_commit_sha, Unset):
            base_commit_sha = UNSET
        else:
            base_commit_sha = self.base_commit_sha

        base_commit_url: None | str | Unset
        if isinstance(self.base_commit_url, Unset):
            base_commit_url = UNSET
        else:
            base_commit_url = self.base_commit_url

        base_ref: None | str | Unset
        if isinstance(self.base_ref, Unset):
            base_ref = UNSET
        else:
            base_ref = self.base_ref

        change_diagram: dict[str, Any] | None | Unset
        if isinstance(self.change_diagram, Unset):
            change_diagram = UNSET
        elif isinstance(self.change_diagram, ChangeDiagramView):
            change_diagram = self.change_diagram.to_dict()
        else:
            change_diagram = self.change_diagram

        change_summary: dict[str, Any] | None | Unset
        if isinstance(self.change_summary, Unset):
            change_summary = UNSET
        elif isinstance(self.change_summary, ChangeSummary):
            change_summary = self.change_summary.to_dict()
        else:
            change_summary = self.change_summary

        check_run_url: None | str | Unset
        if isinstance(self.check_run_url, Unset):
            check_run_url = UNSET
        else:
            check_run_url = self.check_run_url

        code_assessment: dict[str, Any] | None | Unset
        if isinstance(self.code_assessment, Unset):
            code_assessment = UNSET
        elif isinstance(self.code_assessment, CustomerCodeAssessment):
            code_assessment = self.code_assessment.to_dict()
        else:
            code_assessment = self.code_assessment

        compare_url: None | str | Unset
        if isinstance(self.compare_url, Unset):
            compare_url = UNSET
        else:
            compare_url = self.compare_url

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        cost_funding: dict[str, Any] | None | Unset
        if isinstance(self.cost_funding, Unset):
            cost_funding = UNSET
        elif isinstance(self.cost_funding, ReviewCostFunding):
            cost_funding = self.cost_funding.to_dict()
        else:
            cost_funding = self.cost_funding

        cost_microcredits: int | None | Unset
        if isinstance(self.cost_microcredits, Unset):
            cost_microcredits = UNSET
        else:
            cost_microcredits = self.cost_microcredits

        counted_incomplete_causes: (
            list[
                Literal["CHANGED_LINES_UNREAD"]
                | Literal["GITHUB_REFUSED"]
                | Literal["OUT_OF_CREDITS"]
                | Literal["SPEND_LIMIT_REACHED"]
                | Literal["UNKNOWN"]
                | str
            ]
            | Unset
        ) = UNSET
        if not isinstance(self.counted_incomplete_causes, Unset):
            counted_incomplete_causes = []
            for counted_incomplete_causes_item_data in self.counted_incomplete_causes:
                counted_incomplete_causes_item: (
                    Literal["CHANGED_LINES_UNREAD"]
                    | Literal["GITHUB_REFUSED"]
                    | Literal["OUT_OF_CREDITS"]
                    | Literal["SPEND_LIMIT_REACHED"]
                    | Literal["UNKNOWN"]
                    | str
                )
                if isinstance(counted_incomplete_causes_item_data, IncompleteCauseType0):
                    counted_incomplete_causes_item = counted_incomplete_causes_item_data.value
                else:
                    counted_incomplete_causes_item = counted_incomplete_causes_item_data
                counted_incomplete_causes.append(counted_incomplete_causes_item)

        current_head_commit_sha: None | str | Unset
        if isinstance(self.current_head_commit_sha, Unset):
            current_head_commit_sha = UNSET
        else:
            current_head_commit_sha = self.current_head_commit_sha

        deep_review_escalation: dict[str, Any] | None | Unset
        if isinstance(self.deep_review_escalation, Unset):
            deep_review_escalation = UNSET
        elif isinstance(self.deep_review_escalation, DeepReviewEscalation):
            deep_review_escalation = self.deep_review_escalation.to_dict()
        else:
            deep_review_escalation = self.deep_review_escalation

        diff_stats: dict[str, Any] | None | Unset
        if isinstance(self.diff_stats, Unset):
            diff_stats = UNSET
        elif isinstance(self.diff_stats, ReviewDiffStats):
            diff_stats = self.diff_stats.to_dict()
        else:
            diff_stats = self.diff_stats

        environments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.environments, Unset):
            environments = []
            for environments_item_data in self.environments:
                environments_item = environments_item_data.to_dict()
                environments.append(environments_item)

        fix_generation_enabled = self.fix_generation_enabled

        head_commit_sha: None | str | Unset
        if isinstance(self.head_commit_sha, Unset):
            head_commit_sha = UNSET
        else:
            head_commit_sha = self.head_commit_sha

        head_commit_url: None | str | Unset
        if isinstance(self.head_commit_url, Unset):
            head_commit_url = UNSET
        else:
            head_commit_url = self.head_commit_url

        head_ref: None | str | Unset
        if isinstance(self.head_ref, Unset):
            head_ref = UNSET
        else:
            head_ref = self.head_ref

        incomplete_causes: list[Literal["UNKNOWN"] | str] | Unset = UNSET
        if not isinstance(self.incomplete_causes, Unset):
            incomplete_causes = []
            for incomplete_causes_item_data in self.incomplete_causes:
                incomplete_causes_item: Literal["UNKNOWN"] | str
                if isinstance(incomplete_causes_item_data, IncompleteCauseType0):
                    incomplete_causes_item = incomplete_causes_item_data.value
                else:
                    incomplete_causes_item = incomplete_causes_item_data
                incomplete_causes.append(incomplete_causes_item)

        investigation_findings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.investigation_findings, Unset):
            investigation_findings = []
            for investigation_findings_item_data in self.investigation_findings:
                investigation_findings_item = investigation_findings_item_data.to_dict()
                investigation_findings.append(investigation_findings_item)

        is_deep_review = self.is_deep_review

        linked_issues: dict[str, Any] | None | Unset
        if isinstance(self.linked_issues, Unset):
            linked_issues = UNSET
        elif isinstance(self.linked_issues, LinkedIssueCapture):
            linked_issues = self.linked_issues.to_dict()
        else:
            linked_issues = self.linked_issues

        local_reverifications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.local_reverifications, Unset):
            local_reverifications = []
            for local_reverifications_item_data in self.local_reverifications:
                local_reverifications_item = local_reverifications_item_data.to_dict()
                local_reverifications.append(local_reverifications_item)

        merge_gate: dict[str, Any] | None | Unset
        if isinstance(self.merge_gate, Unset):
            merge_gate = UNSET
        elif isinstance(self.merge_gate, PullRequestMergeGate):
            merge_gate = self.merge_gate.to_dict()
        else:
            merge_gate = self.merge_gate

        merge_group_pull_request_numbers: list[int] | Unset = UNSET
        if not isinstance(self.merge_group_pull_request_numbers, Unset):
            merge_group_pull_request_numbers = self.merge_group_pull_request_numbers

        open_items: dict[str, Any] | None | Unset
        if isinstance(self.open_items, Unset):
            open_items = UNSET
        elif isinstance(self.open_items, OpenItemsView):
            open_items = self.open_items.to_dict()
        else:
            open_items = self.open_items

        open_items_observation: dict[str, Any] | None | Unset
        if isinstance(self.open_items_observation, Unset):
            open_items_observation = UNSET
        elif isinstance(self.open_items_observation, ReviewOpenItems):
            open_items_observation = self.open_items_observation.to_dict()
        else:
            open_items_observation = self.open_items_observation

        provider_wait: dict[str, Any] | None | Unset
        if isinstance(self.provider_wait, Unset):
            provider_wait = UNSET
        elif isinstance(self.provider_wait, ProviderWait):
            provider_wait = self.provider_wait.to_dict()
        else:
            provider_wait = self.provider_wait

        publication_detail: None | str | Unset
        if isinstance(self.publication_detail, Unset):
            publication_detail = UNSET
        else:
            publication_detail = self.publication_detail

        pull_request_author_avatar_url: None | str | Unset
        if isinstance(self.pull_request_author_avatar_url, Unset):
            pull_request_author_avatar_url = UNSET
        else:
            pull_request_author_avatar_url = self.pull_request_author_avatar_url

        pull_request_author_github_user_id: int | None | Unset
        if isinstance(self.pull_request_author_github_user_id, Unset):
            pull_request_author_github_user_id = UNSET
        else:
            pull_request_author_github_user_id = self.pull_request_author_github_user_id

        pull_request_author_login: None | str | Unset
        if isinstance(self.pull_request_author_login, Unset):
            pull_request_author_login = UNSET
        else:
            pull_request_author_login = self.pull_request_author_login

        pull_request_author_name: None | str | Unset
        if isinstance(self.pull_request_author_name, Unset):
            pull_request_author_name = UNSET
        else:
            pull_request_author_name = self.pull_request_author_name

        pull_request_author_url: None | str | Unset
        if isinstance(self.pull_request_author_url, Unset):
            pull_request_author_url = UNSET
        else:
            pull_request_author_url = self.pull_request_author_url

        pull_request_draft: bool | None | Unset
        if isinstance(self.pull_request_draft, Unset):
            pull_request_draft = UNSET
        else:
            pull_request_draft = self.pull_request_draft

        pull_request_number: int | None | Unset
        if isinstance(self.pull_request_number, Unset):
            pull_request_number = UNSET
        else:
            pull_request_number = self.pull_request_number

        pull_request_state: None | str | Unset
        if isinstance(self.pull_request_state, Unset):
            pull_request_state = UNSET
        else:
            pull_request_state = self.pull_request_state

        pull_request_title: None | str | Unset
        if isinstance(self.pull_request_title, Unset):
            pull_request_title = UNSET
        else:
            pull_request_title = self.pull_request_title

        pull_request_url: None | str | Unset
        if isinstance(self.pull_request_url, Unset):
            pull_request_url = UNSET
        else:
            pull_request_url = self.pull_request_url

        questions_unavailable_reason: None | str | Unset
        if isinstance(self.questions_unavailable_reason, Unset):
            questions_unavailable_reason = UNSET
        elif isinstance(self.questions_unavailable_reason, QuestionsUnavailableReason):
            questions_unavailable_reason = self.questions_unavailable_reason.value
        else:
            questions_unavailable_reason = self.questions_unavailable_reason

        refresh: dict[str, Any] | None | Unset
        if isinstance(self.refresh, Unset):
            refresh = UNSET
        elif isinstance(self.refresh, RefreshView):
            refresh = self.refresh.to_dict()
        else:
            refresh = self.refresh

        repository_full_name: None | str | Unset
        if isinstance(self.repository_full_name, Unset):
            repository_full_name = UNSET
        else:
            repository_full_name = self.repository_full_name

        repository_id: None | str | Unset
        if isinstance(self.repository_id, Unset):
            repository_id = UNSET
        elif isinstance(self.repository_id, UUID):
            repository_id = str(self.repository_id)
        else:
            repository_id = self.repository_id

        repository_name: None | str | Unset
        if isinstance(self.repository_name, Unset):
            repository_name = UNSET
        else:
            repository_name = self.repository_name

        repository_url: None | str | Unset
        if isinstance(self.repository_url, Unset):
            repository_url = UNSET
        else:
            repository_url = self.repository_url

        requested_by: dict[str, Any] | None | Unset
        if isinstance(self.requested_by, Unset):
            requested_by = UNSET
        elif isinstance(self.requested_by, ActorView):
            requested_by = self.requested_by.to_dict()
        else:
            requested_by = self.requested_by

        review_comment_url: None | str | Unset
        if isinstance(self.review_comment_url, Unset):
            review_comment_url = UNSET
        else:
            review_comment_url = self.review_comment_url

        review_cost_microcredits: int | None | Unset
        if isinstance(self.review_cost_microcredits, Unset):
            review_cost_microcredits = UNSET
        else:
            review_cost_microcredits = self.review_cost_microcredits

        review_retracted_at: None | str | Unset
        if isinstance(self.review_retracted_at, Unset):
            review_retracted_at = UNSET
        elif isinstance(self.review_retracted_at, datetime.datetime):
            review_retracted_at = self.review_retracted_at.isoformat()
        else:
            review_retracted_at = self.review_retracted_at

        run_number: int | None | Unset
        if isinstance(self.run_number, Unset):
            run_number = UNSET
        else:
            run_number = self.run_number

        run_progress: dict[str, Any] | None | Unset
        if isinstance(self.run_progress, Unset):
            run_progress = UNSET
        elif isinstance(self.run_progress, RunProgress):
            run_progress = self.run_progress.to_dict()
        else:
            run_progress = self.run_progress

        stopped_at: None | str | Unset
        if isinstance(self.stopped_at, Unset):
            stopped_at = UNSET
        elif isinstance(self.stopped_at, datetime.datetime):
            stopped_at = self.stopped_at.isoformat()
        else:
            stopped_at = self.stopped_at

        stopped_by: dict[str, Any] | None | Unset
        if isinstance(self.stopped_by, Unset):
            stopped_by = UNSET
        elif isinstance(self.stopped_by, ActorView):
            stopped_by = self.stopped_by.to_dict()
        else:
            stopped_by = self.stopped_by

        stopped_from: None | str | Unset
        if isinstance(self.stopped_from, Unset):
            stopped_from = UNSET
        else:
            stopped_from = self.stopped_from

        submitted_reviews: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.submitted_reviews, Unset):
            submitted_reviews = []
            for submitted_reviews_item_data in self.submitted_reviews:
                submitted_reviews_item = submitted_reviews_item_data.to_dict()
                submitted_reviews.append(submitted_reviews_item)

        superseded_by_review_id: None | str | Unset
        if isinstance(self.superseded_by_review_id, Unset):
            superseded_by_review_id = UNSET
        elif isinstance(self.superseded_by_review_id, UUID):
            superseded_by_review_id = str(self.superseded_by_review_id)
        else:
            superseded_by_review_id = self.superseded_by_review_id

        trigger_source: None | str | Unset
        if isinstance(self.trigger_source, Unset):
            trigger_source = UNSET
        elif isinstance(self.trigger_source, PatchTriggerSource):
            trigger_source = self.trigger_source.value
        else:
            trigger_source = self.trigger_source

        walkthrough: dict[str, Any] | None | Unset
        if isinstance(self.walkthrough, Unset):
            walkthrough = UNSET
        elif isinstance(self.walkthrough, WalkthroughView):
            walkthrough = self.walkthrough.to_dict()
        else:
            walkthrough = self.walkthrough

        change_url: None | str | Unset
        if isinstance(self.change_url, Unset):
            change_url = UNSET
        else:
            change_url = self.change_url

        source_provider: None | str | Unset
        if isinstance(self.source_provider, Unset):
            source_provider = UNSET
        else:
            source_provider = self.source_provider

        model_budget_bounds: list[str] | Unset = UNSET
        if not isinstance(self.model_budget_bounds, Unset):
            model_budget_bounds = []
            for model_budget_bounds_item_data in self.model_budget_bounds:
                model_budget_bounds_item = model_budget_bounds_item_data.value
                model_budget_bounds.append(model_budget_bounds_item)

        review_posture: None | str | Unset
        if isinstance(self.review_posture, Unset):
            review_posture = UNSET
        elif isinstance(self.review_posture, ReviewPosture):
            review_posture = self.review_posture.value
        else:
            review_posture = self.review_posture

        comment_guidance: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.comment_guidance, Unset):
            comment_guidance = []
            for comment_guidance_item_data in self.comment_guidance:
                comment_guidance_item = comment_guidance_item_data.to_dict()
                comment_guidance.append(comment_guidance_item)

        environment_coverage: (
            Literal["CHECKED"] | Literal["NOT_CHECKED"] | Literal["UNKNOWN"] | None | Unset
        )
        if isinstance(self.environment_coverage, Unset):
            environment_coverage = UNSET
        else:
            environment_coverage = self.environment_coverage

        line_counts: dict[str, Any] | None | Unset
        if isinstance(self.line_counts, Unset):
            line_counts = UNSET
        elif isinstance(self.line_counts, ReviewDiffStats):
            line_counts = self.line_counts.to_dict()
        else:
            line_counts = self.line_counts

        canonical_run_address_matches: bool | None | Unset
        if isinstance(self.canonical_run_address_matches, Unset):
            canonical_run_address_matches = UNSET
        else:
            canonical_run_address_matches = self.canonical_run_address_matches

        has_step_walkthrough: bool | None | Unset
        if isinstance(self.has_step_walkthrough, Unset):
            has_step_walkthrough = UNSET
        else:
            has_step_walkthrough = self.has_step_walkthrough

        has_walkthrough: bool | None | Unset
        if isinstance(self.has_walkthrough, Unset):
            has_walkthrough = UNSET
        else:
            has_walkthrough = self.has_walkthrough

        source_provider_host: None | str | Unset
        if isinstance(self.source_provider_host, Unset):
            source_provider_host = UNSET
        else:
            source_provider_host = self.source_provider_host

        gitlab_overview_url: None | str | Unset
        if isinstance(self.gitlab_overview_url, Unset):
            gitlab_overview_url = UNSET
        else:
            gitlab_overview_url = self.gitlab_overview_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "actions": actions,
                "assessment_count": assessment_count,
                "assessments": assessments,
                "created_at": created_at,
                "environment_display_names": environment_display_names,
                "finding_count": finding_count,
                "id": id,
                "kind": kind,
                "public_key": public_key,
                "publication": publication,
                "related_reviews": related_reviews,
                "status": status,
                "stoppable": stoppable,
                "subjects": subjects,
                "trigger_origin": trigger_origin,
            }
        )
        if audit_mode is not UNSET:
            field_dict["audit_mode"] = audit_mode
        if base_branch_commit_sha is not UNSET:
            field_dict["base_branch_commit_sha"] = base_branch_commit_sha
        if base_commit_sha is not UNSET:
            field_dict["base_commit_sha"] = base_commit_sha
        if base_commit_url is not UNSET:
            field_dict["base_commit_url"] = base_commit_url
        if base_ref is not UNSET:
            field_dict["base_ref"] = base_ref
        if change_diagram is not UNSET:
            field_dict["change_diagram"] = change_diagram
        if change_summary is not UNSET:
            field_dict["change_summary"] = change_summary
        if check_run_url is not UNSET:
            field_dict["check_run_url"] = check_run_url
        if code_assessment is not UNSET:
            field_dict["code_assessment"] = code_assessment
        if compare_url is not UNSET:
            field_dict["compare_url"] = compare_url
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if cost_funding is not UNSET:
            field_dict["cost_funding"] = cost_funding
        if cost_microcredits is not UNSET:
            field_dict["cost_microcredits"] = cost_microcredits
        if counted_incomplete_causes is not UNSET:
            field_dict["counted_incomplete_causes"] = counted_incomplete_causes
        if current_head_commit_sha is not UNSET:
            field_dict["current_head_commit_sha"] = current_head_commit_sha
        if deep_review_escalation is not UNSET:
            field_dict["deep_review_escalation"] = deep_review_escalation
        if diff_stats is not UNSET:
            field_dict["diff_stats"] = diff_stats
        if environments is not UNSET:
            field_dict["environments"] = environments
        if fix_generation_enabled is not UNSET:
            field_dict["fix_generation_enabled"] = fix_generation_enabled
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha
        if head_commit_url is not UNSET:
            field_dict["head_commit_url"] = head_commit_url
        if head_ref is not UNSET:
            field_dict["head_ref"] = head_ref
        if incomplete_causes is not UNSET:
            field_dict["incomplete_causes"] = incomplete_causes
        if investigation_findings is not UNSET:
            field_dict["investigation_findings"] = investigation_findings
        if is_deep_review is not UNSET:
            field_dict["is_deep_review"] = is_deep_review
        if linked_issues is not UNSET:
            field_dict["linked_issues"] = linked_issues
        if local_reverifications is not UNSET:
            field_dict["local_reverifications"] = local_reverifications
        if merge_gate is not UNSET:
            field_dict["merge_gate"] = merge_gate
        if merge_group_pull_request_numbers is not UNSET:
            field_dict["merge_group_pull_request_numbers"] = merge_group_pull_request_numbers
        if open_items is not UNSET:
            field_dict["open_items"] = open_items
        if open_items_observation is not UNSET:
            field_dict["open_items_observation"] = open_items_observation
        if provider_wait is not UNSET:
            field_dict["provider_wait"] = provider_wait
        if publication_detail is not UNSET:
            field_dict["publication_detail"] = publication_detail
        if pull_request_author_avatar_url is not UNSET:
            field_dict["pull_request_author_avatar_url"] = pull_request_author_avatar_url
        if pull_request_author_github_user_id is not UNSET:
            field_dict["pull_request_author_github_user_id"] = pull_request_author_github_user_id
        if pull_request_author_login is not UNSET:
            field_dict["pull_request_author_login"] = pull_request_author_login
        if pull_request_author_name is not UNSET:
            field_dict["pull_request_author_name"] = pull_request_author_name
        if pull_request_author_url is not UNSET:
            field_dict["pull_request_author_url"] = pull_request_author_url
        if pull_request_draft is not UNSET:
            field_dict["pull_request_draft"] = pull_request_draft
        if pull_request_number is not UNSET:
            field_dict["pull_request_number"] = pull_request_number
        if pull_request_state is not UNSET:
            field_dict["pull_request_state"] = pull_request_state
        if pull_request_title is not UNSET:
            field_dict["pull_request_title"] = pull_request_title
        if pull_request_url is not UNSET:
            field_dict["pull_request_url"] = pull_request_url
        if questions_unavailable_reason is not UNSET:
            field_dict["questions_unavailable_reason"] = questions_unavailable_reason
        if refresh is not UNSET:
            field_dict["refresh"] = refresh
        if repository_full_name is not UNSET:
            field_dict["repository_full_name"] = repository_full_name
        if repository_id is not UNSET:
            field_dict["repository_id"] = repository_id
        if repository_name is not UNSET:
            field_dict["repository_name"] = repository_name
        if repository_url is not UNSET:
            field_dict["repository_url"] = repository_url
        if requested_by is not UNSET:
            field_dict["requested_by"] = requested_by
        if review_comment_url is not UNSET:
            field_dict["review_comment_url"] = review_comment_url
        if review_cost_microcredits is not UNSET:
            field_dict["review_cost_microcredits"] = review_cost_microcredits
        if review_retracted_at is not UNSET:
            field_dict["review_retracted_at"] = review_retracted_at
        if run_number is not UNSET:
            field_dict["run_number"] = run_number
        if run_progress is not UNSET:
            field_dict["run_progress"] = run_progress
        if stopped_at is not UNSET:
            field_dict["stopped_at"] = stopped_at
        if stopped_by is not UNSET:
            field_dict["stopped_by"] = stopped_by
        if stopped_from is not UNSET:
            field_dict["stopped_from"] = stopped_from
        if submitted_reviews is not UNSET:
            field_dict["submitted_reviews"] = submitted_reviews
        if superseded_by_review_id is not UNSET:
            field_dict["superseded_by_review_id"] = superseded_by_review_id
        if trigger_source is not UNSET:
            field_dict["trigger_source"] = trigger_source
        if walkthrough is not UNSET:
            field_dict["walkthrough"] = walkthrough
        if change_url is not UNSET:
            field_dict["change_url"] = change_url
        if source_provider is not UNSET:
            field_dict["source_provider"] = source_provider
        if model_budget_bounds is not UNSET:
            field_dict["model_budget_bounds"] = model_budget_bounds
        if review_posture is not UNSET:
            field_dict["review_posture"] = review_posture
        if comment_guidance is not UNSET:
            field_dict["comment_guidance"] = comment_guidance
        if environment_coverage is not UNSET:
            field_dict["environment_coverage"] = environment_coverage
        if line_counts is not UNSET:
            field_dict["line_counts"] = line_counts
        if canonical_run_address_matches is not UNSET:
            field_dict["canonical_run_address_matches"] = canonical_run_address_matches
        if has_step_walkthrough is not UNSET:
            field_dict["has_step_walkthrough"] = has_step_walkthrough
        if has_walkthrough is not UNSET:
            field_dict["has_walkthrough"] = has_walkthrough
        if source_provider_host is not UNSET:
            field_dict["source_provider_host"] = source_provider_host
        if gitlab_overview_url is not UNSET:
            field_dict["gitlab_overview_url"] = gitlab_overview_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.actor_view import ActorView  # noqa: PLC0415
        from ..models.change_diagram_view import ChangeDiagramView  # noqa: PLC0415
        from ..models.change_summary import ChangeSummary  # noqa: PLC0415
        from ..models.customer_assessment import CustomerAssessment  # noqa: PLC0415
        from ..models.customer_code_assessment import CustomerCodeAssessment  # noqa: PLC0415
        from ..models.deep_review_escalation import DeepReviewEscalation  # noqa: PLC0415
        from ..models.environment_check import EnvironmentCheck  # noqa: PLC0415
        from ..models.linked_issue_capture import LinkedIssueCapture  # noqa: PLC0415
        from ..models.local_reverification import LocalReverification  # noqa: PLC0415
        from ..models.open_items_view import OpenItemsView  # noqa: PLC0415
        from ..models.provider_wait import ProviderWait  # noqa: PLC0415
        from ..models.pull_request_merge_gate import PullRequestMergeGate  # noqa: PLC0415
        from ..models.recorded_comment_guidance import RecordedCommentGuidance  # noqa: PLC0415
        from ..models.refresh_view import RefreshView  # noqa: PLC0415
        from ..models.related_review import RelatedReview  # noqa: PLC0415
        from ..models.review_actions import ReviewActions  # noqa: PLC0415
        from ..models.review_cost_funding import ReviewCostFunding  # noqa: PLC0415
        from ..models.review_diff_stats import ReviewDiffStats  # noqa: PLC0415
        from ..models.review_investigation_finding import ReviewInvestigationFinding  # noqa: PLC0415
        from ..models.review_open_items import ReviewOpenItems  # noqa: PLC0415
        from ..models.run_progress import RunProgress  # noqa: PLC0415
        from ..models.subject_view import SubjectView  # noqa: PLC0415
        from ..models.submitted_review import SubmittedReview  # noqa: PLC0415
        from ..models.walkthrough_view import WalkthroughView  # noqa: PLC0415

        d = dict(src_dict)
        actions = ReviewActions.from_dict(d.pop("actions"))

        assessment_count = d.pop("assessment_count")

        assessments = []
        _assessments = d.pop("assessments")
        for assessments_item_data in _assessments:
            assessments_item = CustomerAssessment.from_dict(assessments_item_data)

            assessments.append(assessments_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        environment_display_names = cast(list[str], d.pop("environment_display_names"))

        finding_count = d.pop("finding_count")

        id = UUID(d.pop("id"))

        kind = d.pop("kind")

        public_key = d.pop("public_key")

        publication = d.pop("publication")

        related_reviews = []
        _related_reviews = d.pop("related_reviews")
        for related_reviews_item_data in _related_reviews:
            related_reviews_item = RelatedReview.from_dict(related_reviews_item_data)

            related_reviews.append(related_reviews_item)

        status = d.pop("status")

        stoppable = d.pop("stoppable")

        subjects = []
        _subjects = d.pop("subjects")
        for subjects_item_data in _subjects:
            subjects_item = SubjectView.from_dict(subjects_item_data)

            subjects.append(subjects_item)

        trigger_origin = d.pop("trigger_origin")

        def _parse_audit_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        audit_mode = _parse_audit_mode(d.pop("audit_mode", UNSET))

        def _parse_base_branch_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_branch_commit_sha = _parse_base_branch_commit_sha(
            d.pop("base_branch_commit_sha", UNSET)
        )

        def _parse_base_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_commit_sha = _parse_base_commit_sha(d.pop("base_commit_sha", UNSET))

        def _parse_base_commit_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_commit_url = _parse_base_commit_url(d.pop("base_commit_url", UNSET))

        def _parse_base_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        base_ref = _parse_base_ref(d.pop("base_ref", UNSET))

        def _parse_change_diagram(data: object) -> ChangeDiagramView | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_diagram_type_0 = ChangeDiagramView.from_dict(data)

                return change_diagram_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChangeDiagramView | None | Unset, data)

        change_diagram = _parse_change_diagram(d.pop("change_diagram", UNSET))

        def _parse_change_summary(data: object) -> ChangeSummary | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                change_summary_type_0 = ChangeSummary.from_dict(data)

                return change_summary_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ChangeSummary | None | Unset, data)

        change_summary = _parse_change_summary(d.pop("change_summary", UNSET))

        def _parse_check_run_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        check_run_url = _parse_check_run_url(d.pop("check_run_url", UNSET))

        def _parse_code_assessment(data: object) -> CustomerCodeAssessment | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                code_assessment_type_0 = CustomerCodeAssessment.from_dict(data)

                return code_assessment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomerCodeAssessment | None | Unset, data)

        code_assessment = _parse_code_assessment(d.pop("code_assessment", UNSET))

        def _parse_compare_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        compare_url = _parse_compare_url(d.pop("compare_url", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        def _parse_cost_funding(data: object) -> None | ReviewCostFunding | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_funding_type_0 = ReviewCostFunding.from_dict(data)

                return cost_funding_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewCostFunding | Unset, data)

        cost_funding = _parse_cost_funding(d.pop("cost_funding", UNSET))

        def _parse_cost_microcredits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cost_microcredits = _parse_cost_microcredits(d.pop("cost_microcredits", UNSET))

        _counted_incomplete_causes = d.pop("counted_incomplete_causes", UNSET)
        counted_incomplete_causes: (
            list[
                IncompleteCauseType0
                | Literal["CHANGED_LINES_UNREAD"]
                | Literal["GITHUB_REFUSED"]
                | Literal["OUT_OF_CREDITS"]
                | Literal["SPEND_LIMIT_REACHED"]
                | Literal["UNKNOWN"]
                | str
            ]
            | Unset
        ) = UNSET
        if _counted_incomplete_causes is not UNSET:
            counted_incomplete_causes = []
            for counted_incomplete_causes_item_data in _counted_incomplete_causes:

                def _parse_counted_incomplete_causes_item(
                    data: object,
                ) -> (
                    IncompleteCauseType0
                    | Literal["CHANGED_LINES_UNREAD"]
                    | Literal["GITHUB_REFUSED"]
                    | Literal["OUT_OF_CREDITS"]
                    | Literal["SPEND_LIMIT_REACHED"]
                    | Literal["UNKNOWN"]
                    | str
                ):
                    try:
                        if not isinstance(data, str):
                            raise TypeError()
                        componentsschemas_incomplete_cause_type_0 = IncompleteCauseType0(data)

                        return componentsschemas_incomplete_cause_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "UNKNOWN"):
                            raise TypeError()
                        componentsschemas_incomplete_cause_type_1 = cast(Literal["UNKNOWN"], data)
                        if componentsschemas_incomplete_cause_type_1 != "UNKNOWN":
                            raise ValueError(
                                f"/components/schemas/IncompleteCause_type_1 must match const 'UNKNOWN', got '{componentsschemas_incomplete_cause_type_1}'"
                            )
                        return componentsschemas_incomplete_cause_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "OUT_OF_CREDITS"):
                            raise TypeError()
                        componentsschemas_credit_refusal_cause_type_0 = cast(
                            Literal["OUT_OF_CREDITS"], data
                        )
                        if componentsschemas_credit_refusal_cause_type_0 != "OUT_OF_CREDITS":
                            raise ValueError(
                                f"/components/schemas/CreditRefusalCause_type_0 must match const 'OUT_OF_CREDITS', got '{componentsschemas_credit_refusal_cause_type_0}'"
                            )
                        return componentsschemas_credit_refusal_cause_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "SPEND_LIMIT_REACHED"):
                            raise TypeError()
                        componentsschemas_credit_refusal_cause_type_1 = cast(
                            Literal["SPEND_LIMIT_REACHED"], data
                        )
                        if componentsschemas_credit_refusal_cause_type_1 != "SPEND_LIMIT_REACHED":
                            raise ValueError(
                                f"/components/schemas/CreditRefusalCause_type_1 must match const 'SPEND_LIMIT_REACHED', got '{componentsschemas_credit_refusal_cause_type_1}'"
                            )
                        return componentsschemas_credit_refusal_cause_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "GITHUB_REFUSED"):
                            raise TypeError()
                        componentsschemas_installation_refusal_cause_type_0 = cast(
                            Literal["GITHUB_REFUSED"], data
                        )
                        if componentsschemas_installation_refusal_cause_type_0 != "GITHUB_REFUSED":
                            raise ValueError(
                                f"/components/schemas/InstallationRefusalCause_type_0 must match const 'GITHUB_REFUSED', got '{componentsschemas_installation_refusal_cause_type_0}'"
                            )
                        return componentsschemas_installation_refusal_cause_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "CHANGED_LINES_UNREAD"):
                            raise TypeError()
                        componentsschemas_unread_cause_type_0 = cast(
                            Literal["CHANGED_LINES_UNREAD"], data
                        )
                        if componentsschemas_unread_cause_type_0 != "CHANGED_LINES_UNREAD":
                            raise ValueError(
                                f"/components/schemas/UnreadCause_type_0 must match const 'CHANGED_LINES_UNREAD', got '{componentsschemas_unread_cause_type_0}'"
                            )
                        return componentsschemas_unread_cause_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(
                        IncompleteCauseType0
                        | Literal["CHANGED_LINES_UNREAD"]
                        | Literal["GITHUB_REFUSED"]
                        | Literal["OUT_OF_CREDITS"]
                        | Literal["SPEND_LIMIT_REACHED"]
                        | Literal["UNKNOWN"]
                        | str,
                        data,
                    )

                counted_incomplete_causes_item = _parse_counted_incomplete_causes_item(
                    counted_incomplete_causes_item_data
                )

                counted_incomplete_causes.append(counted_incomplete_causes_item)

        def _parse_current_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        current_head_commit_sha = _parse_current_head_commit_sha(
            d.pop("current_head_commit_sha", UNSET)
        )

        def _parse_deep_review_escalation(data: object) -> DeepReviewEscalation | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                deep_review_escalation_type_0 = DeepReviewEscalation.from_dict(data)

                return deep_review_escalation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DeepReviewEscalation | None | Unset, data)

        deep_review_escalation = _parse_deep_review_escalation(
            d.pop("deep_review_escalation", UNSET)
        )

        def _parse_diff_stats(data: object) -> None | ReviewDiffStats | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                diff_stats_type_0 = ReviewDiffStats.from_dict(data)

                return diff_stats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewDiffStats | Unset, data)

        diff_stats = _parse_diff_stats(d.pop("diff_stats", UNSET))

        _environments = d.pop("environments", UNSET)
        environments: list[EnvironmentCheck] | Unset = UNSET
        if _environments is not UNSET:
            environments = []
            for environments_item_data in _environments:
                environments_item = EnvironmentCheck.from_dict(environments_item_data)

                environments.append(environments_item)

        fix_generation_enabled = d.pop("fix_generation_enabled", UNSET)

        def _parse_head_commit_sha(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_sha = _parse_head_commit_sha(d.pop("head_commit_sha", UNSET))

        def _parse_head_commit_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_commit_url = _parse_head_commit_url(d.pop("head_commit_url", UNSET))

        def _parse_head_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        head_ref = _parse_head_ref(d.pop("head_ref", UNSET))

        _incomplete_causes = d.pop("incomplete_causes", UNSET)
        incomplete_causes: list[IncompleteCauseType0 | Literal["UNKNOWN"] | str] | Unset = UNSET
        if _incomplete_causes is not UNSET:
            incomplete_causes = []
            for incomplete_causes_item_data in _incomplete_causes:

                def _parse_incomplete_causes_item(
                    data: object,
                ) -> IncompleteCauseType0 | Literal["UNKNOWN"] | str:
                    try:
                        if not isinstance(data, str):
                            raise TypeError()
                        componentsschemas_incomplete_cause_type_0 = IncompleteCauseType0(data)

                        return componentsschemas_incomplete_cause_type_0
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    try:
                        if not (type(data) is str and data == "UNKNOWN"):
                            raise TypeError()
                        componentsschemas_incomplete_cause_type_1 = cast(Literal["UNKNOWN"], data)
                        if componentsschemas_incomplete_cause_type_1 != "UNKNOWN":
                            raise ValueError(
                                f"/components/schemas/IncompleteCause_type_1 must match const 'UNKNOWN', got '{componentsschemas_incomplete_cause_type_1}'"
                            )
                        return componentsschemas_incomplete_cause_type_1
                    except (TypeError, ValueError, AttributeError, KeyError):
                        pass
                    return cast(IncompleteCauseType0 | Literal["UNKNOWN"] | str, data)

                incomplete_causes_item = _parse_incomplete_causes_item(incomplete_causes_item_data)

                incomplete_causes.append(incomplete_causes_item)

        _investigation_findings = d.pop("investigation_findings", UNSET)
        investigation_findings: list[ReviewInvestigationFinding] | Unset = UNSET
        if _investigation_findings is not UNSET:
            investigation_findings = []
            for investigation_findings_item_data in _investigation_findings:
                investigation_findings_item = ReviewInvestigationFinding.from_dict(
                    investigation_findings_item_data
                )

                investigation_findings.append(investigation_findings_item)

        is_deep_review = d.pop("is_deep_review", UNSET)

        def _parse_linked_issues(data: object) -> LinkedIssueCapture | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                linked_issues_type_0 = LinkedIssueCapture.from_dict(data)

                return linked_issues_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(LinkedIssueCapture | None | Unset, data)

        linked_issues = _parse_linked_issues(d.pop("linked_issues", UNSET))

        _local_reverifications = d.pop("local_reverifications", UNSET)
        local_reverifications: list[LocalReverification] | Unset = UNSET
        if _local_reverifications is not UNSET:
            local_reverifications = []
            for local_reverifications_item_data in _local_reverifications:
                local_reverifications_item = LocalReverification.from_dict(
                    local_reverifications_item_data
                )

                local_reverifications.append(local_reverifications_item)

        def _parse_merge_gate(data: object) -> None | PullRequestMergeGate | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                merge_gate_type_0 = PullRequestMergeGate.from_dict(data)

                return merge_gate_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PullRequestMergeGate | Unset, data)

        merge_gate = _parse_merge_gate(d.pop("merge_gate", UNSET))

        merge_group_pull_request_numbers = cast(
            list[int], d.pop("merge_group_pull_request_numbers", UNSET)
        )

        def _parse_open_items(data: object) -> None | OpenItemsView | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                open_items_type_0 = OpenItemsView.from_dict(data)

                return open_items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | OpenItemsView | Unset, data)

        open_items = _parse_open_items(d.pop("open_items", UNSET))

        def _parse_open_items_observation(data: object) -> None | ReviewOpenItems | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                open_items_observation_type_0 = ReviewOpenItems.from_dict(data)

                return open_items_observation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewOpenItems | Unset, data)

        open_items_observation = _parse_open_items_observation(
            d.pop("open_items_observation", UNSET)
        )

        def _parse_provider_wait(data: object) -> None | ProviderWait | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                provider_wait_type_0 = ProviderWait.from_dict(data)

                return provider_wait_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ProviderWait | Unset, data)

        provider_wait = _parse_provider_wait(d.pop("provider_wait", UNSET))

        def _parse_publication_detail(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        publication_detail = _parse_publication_detail(d.pop("publication_detail", UNSET))

        def _parse_pull_request_author_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_author_avatar_url = _parse_pull_request_author_avatar_url(
            d.pop("pull_request_author_avatar_url", UNSET)
        )

        def _parse_pull_request_author_github_user_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pull_request_author_github_user_id = _parse_pull_request_author_github_user_id(
            d.pop("pull_request_author_github_user_id", UNSET)
        )

        def _parse_pull_request_author_login(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_author_login = _parse_pull_request_author_login(
            d.pop("pull_request_author_login", UNSET)
        )

        def _parse_pull_request_author_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_author_name = _parse_pull_request_author_name(
            d.pop("pull_request_author_name", UNSET)
        )

        def _parse_pull_request_author_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_author_url = _parse_pull_request_author_url(
            d.pop("pull_request_author_url", UNSET)
        )

        def _parse_pull_request_draft(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        pull_request_draft = _parse_pull_request_draft(d.pop("pull_request_draft", UNSET))

        def _parse_pull_request_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        pull_request_number = _parse_pull_request_number(d.pop("pull_request_number", UNSET))

        def _parse_pull_request_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_state = _parse_pull_request_state(d.pop("pull_request_state", UNSET))

        def _parse_pull_request_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_title = _parse_pull_request_title(d.pop("pull_request_title", UNSET))

        def _parse_pull_request_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pull_request_url = _parse_pull_request_url(d.pop("pull_request_url", UNSET))

        def _parse_questions_unavailable_reason(
            data: object,
        ) -> None | QuestionsUnavailableReason | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                questions_unavailable_reason_type_0 = QuestionsUnavailableReason(data)

                return questions_unavailable_reason_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | QuestionsUnavailableReason | Unset, data)

        questions_unavailable_reason = _parse_questions_unavailable_reason(
            d.pop("questions_unavailable_reason", UNSET)
        )

        def _parse_refresh(data: object) -> None | RefreshView | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                refresh_type_0 = RefreshView.from_dict(data)

                return refresh_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RefreshView | Unset, data)

        refresh = _parse_refresh(d.pop("refresh", UNSET))

        def _parse_repository_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repository_full_name = _parse_repository_full_name(d.pop("repository_full_name", UNSET))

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

        def _parse_repository_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repository_name = _parse_repository_name(d.pop("repository_name", UNSET))

        def _parse_repository_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        repository_url = _parse_repository_url(d.pop("repository_url", UNSET))

        def _parse_requested_by(data: object) -> ActorView | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                requested_by_type_0 = ActorView.from_dict(data)

                return requested_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActorView | None | Unset, data)

        requested_by = _parse_requested_by(d.pop("requested_by", UNSET))

        def _parse_review_comment_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        review_comment_url = _parse_review_comment_url(d.pop("review_comment_url", UNSET))

        def _parse_review_cost_microcredits(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        review_cost_microcredits = _parse_review_cost_microcredits(
            d.pop("review_cost_microcredits", UNSET)
        )

        def _parse_review_retracted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_retracted_at_type_0 = datetime.datetime.fromisoformat(data)

                return review_retracted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        review_retracted_at = _parse_review_retracted_at(d.pop("review_retracted_at", UNSET))

        def _parse_run_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        run_number = _parse_run_number(d.pop("run_number", UNSET))

        def _parse_run_progress(data: object) -> None | RunProgress | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                run_progress_type_0 = RunProgress.from_dict(data)

                return run_progress_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | RunProgress | Unset, data)

        run_progress = _parse_run_progress(d.pop("run_progress", UNSET))

        def _parse_stopped_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                stopped_at_type_0 = datetime.datetime.fromisoformat(data)

                return stopped_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        stopped_at = _parse_stopped_at(d.pop("stopped_at", UNSET))

        def _parse_stopped_by(data: object) -> ActorView | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                stopped_by_type_0 = ActorView.from_dict(data)

                return stopped_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ActorView | None | Unset, data)

        stopped_by = _parse_stopped_by(d.pop("stopped_by", UNSET))

        def _parse_stopped_from(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stopped_from = _parse_stopped_from(d.pop("stopped_from", UNSET))

        _submitted_reviews = d.pop("submitted_reviews", UNSET)
        submitted_reviews: list[SubmittedReview] | Unset = UNSET
        if _submitted_reviews is not UNSET:
            submitted_reviews = []
            for submitted_reviews_item_data in _submitted_reviews:
                submitted_reviews_item = SubmittedReview.from_dict(submitted_reviews_item_data)

                submitted_reviews.append(submitted_reviews_item)

        def _parse_superseded_by_review_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                superseded_by_review_id_type_0 = UUID(data)

                return superseded_by_review_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        superseded_by_review_id = _parse_superseded_by_review_id(
            d.pop("superseded_by_review_id", UNSET)
        )

        def _parse_trigger_source(data: object) -> None | PatchTriggerSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trigger_source_type_0 = PatchTriggerSource(data)

                return trigger_source_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PatchTriggerSource | Unset, data)

        trigger_source = _parse_trigger_source(d.pop("trigger_source", UNSET))

        def _parse_walkthrough(data: object) -> None | Unset | WalkthroughView:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                walkthrough_type_0 = WalkthroughView.from_dict(data)

                return walkthrough_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WalkthroughView, data)

        walkthrough = _parse_walkthrough(d.pop("walkthrough", UNSET))

        def _parse_change_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_url = _parse_change_url(d.pop("change_url", UNSET))

        def _parse_source_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_provider = _parse_source_provider(d.pop("source_provider", UNSET))

        _model_budget_bounds = d.pop("model_budget_bounds", UNSET)
        model_budget_bounds: list[ModelBudgetBound] | Unset = UNSET
        if _model_budget_bounds is not UNSET:
            model_budget_bounds = []
            for model_budget_bounds_item_data in _model_budget_bounds:
                model_budget_bounds_item = ModelBudgetBound(model_budget_bounds_item_data)

                model_budget_bounds.append(model_budget_bounds_item)

        def _parse_review_posture(data: object) -> None | ReviewPosture | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                review_posture_type_0 = ReviewPosture(data)

                return review_posture_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewPosture | Unset, data)

        review_posture = _parse_review_posture(d.pop("review_posture", UNSET))

        _comment_guidance = d.pop("comment_guidance", UNSET)
        comment_guidance: list[RecordedCommentGuidance] | Unset = UNSET
        if _comment_guidance is not UNSET:
            comment_guidance = []
            for comment_guidance_item_data in _comment_guidance:
                comment_guidance_item = RecordedCommentGuidance.from_dict(
                    comment_guidance_item_data
                )

                comment_guidance.append(comment_guidance_item)

        def _parse_environment_coverage(
            data: object,
        ) -> Literal["CHECKED"] | Literal["NOT_CHECKED"] | Literal["UNKNOWN"] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not (type(data) is str and data == "CHECKED"):
                    raise TypeError()
                componentsschemas_environment_coverage_type_0 = cast(Literal["CHECKED"], data)
                if componentsschemas_environment_coverage_type_0 != "CHECKED":
                    raise ValueError(
                        f"/components/schemas/EnvironmentCoverage_type_0 must match const 'CHECKED', got '{componentsschemas_environment_coverage_type_0}'"
                    )
                return componentsschemas_environment_coverage_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "NOT_CHECKED"):
                    raise TypeError()
                componentsschemas_environment_coverage_type_1 = cast(Literal["NOT_CHECKED"], data)
                if componentsschemas_environment_coverage_type_1 != "NOT_CHECKED":
                    raise ValueError(
                        f"/components/schemas/EnvironmentCoverage_type_1 must match const 'NOT_CHECKED', got '{componentsschemas_environment_coverage_type_1}'"
                    )
                return componentsschemas_environment_coverage_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not (type(data) is str and data == "UNKNOWN"):
                    raise TypeError()
                componentsschemas_environment_coverage_type_2 = cast(Literal["UNKNOWN"], data)
                if componentsschemas_environment_coverage_type_2 != "UNKNOWN":
                    raise ValueError(
                        f"/components/schemas/EnvironmentCoverage_type_2 must match const 'UNKNOWN', got '{componentsschemas_environment_coverage_type_2}'"
                    )
                return componentsschemas_environment_coverage_type_2
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                Literal["CHECKED"] | Literal["NOT_CHECKED"] | Literal["UNKNOWN"] | None | Unset,
                data,
            )

        environment_coverage = _parse_environment_coverage(d.pop("environment_coverage", UNSET))

        def _parse_line_counts(data: object) -> None | ReviewDiffStats | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                line_counts_type_0 = ReviewDiffStats.from_dict(data)

                return line_counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReviewDiffStats | Unset, data)

        line_counts = _parse_line_counts(d.pop("line_counts", UNSET))

        def _parse_canonical_run_address_matches(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        canonical_run_address_matches = _parse_canonical_run_address_matches(
            d.pop("canonical_run_address_matches", UNSET)
        )

        def _parse_has_step_walkthrough(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_step_walkthrough = _parse_has_step_walkthrough(d.pop("has_step_walkthrough", UNSET))

        def _parse_has_walkthrough(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        has_walkthrough = _parse_has_walkthrough(d.pop("has_walkthrough", UNSET))

        def _parse_source_provider_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_provider_host = _parse_source_provider_host(d.pop("source_provider_host", UNSET))

        def _parse_gitlab_overview_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gitlab_overview_url = _parse_gitlab_overview_url(d.pop("gitlab_overview_url", UNSET))

        customer_review_detail = cls(
            actions=actions,
            assessment_count=assessment_count,
            assessments=assessments,
            created_at=created_at,
            environment_display_names=environment_display_names,
            finding_count=finding_count,
            id=id,
            kind=kind,
            public_key=public_key,
            publication=publication,
            related_reviews=related_reviews,
            status=status,
            stoppable=stoppable,
            subjects=subjects,
            trigger_origin=trigger_origin,
            audit_mode=audit_mode,
            base_branch_commit_sha=base_branch_commit_sha,
            base_commit_sha=base_commit_sha,
            base_commit_url=base_commit_url,
            base_ref=base_ref,
            change_diagram=change_diagram,
            change_summary=change_summary,
            check_run_url=check_run_url,
            code_assessment=code_assessment,
            compare_url=compare_url,
            completed_at=completed_at,
            cost_funding=cost_funding,
            cost_microcredits=cost_microcredits,
            counted_incomplete_causes=counted_incomplete_causes,
            current_head_commit_sha=current_head_commit_sha,
            deep_review_escalation=deep_review_escalation,
            diff_stats=diff_stats,
            environments=environments,
            fix_generation_enabled=fix_generation_enabled,
            head_commit_sha=head_commit_sha,
            head_commit_url=head_commit_url,
            head_ref=head_ref,
            incomplete_causes=incomplete_causes,
            investigation_findings=investigation_findings,
            is_deep_review=is_deep_review,
            linked_issues=linked_issues,
            local_reverifications=local_reverifications,
            merge_gate=merge_gate,
            merge_group_pull_request_numbers=merge_group_pull_request_numbers,
            open_items=open_items,
            open_items_observation=open_items_observation,
            provider_wait=provider_wait,
            publication_detail=publication_detail,
            pull_request_author_avatar_url=pull_request_author_avatar_url,
            pull_request_author_github_user_id=pull_request_author_github_user_id,
            pull_request_author_login=pull_request_author_login,
            pull_request_author_name=pull_request_author_name,
            pull_request_author_url=pull_request_author_url,
            pull_request_draft=pull_request_draft,
            pull_request_number=pull_request_number,
            pull_request_state=pull_request_state,
            pull_request_title=pull_request_title,
            pull_request_url=pull_request_url,
            questions_unavailable_reason=questions_unavailable_reason,
            refresh=refresh,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            repository_name=repository_name,
            repository_url=repository_url,
            requested_by=requested_by,
            review_comment_url=review_comment_url,
            review_cost_microcredits=review_cost_microcredits,
            review_retracted_at=review_retracted_at,
            run_number=run_number,
            run_progress=run_progress,
            stopped_at=stopped_at,
            stopped_by=stopped_by,
            stopped_from=stopped_from,
            submitted_reviews=submitted_reviews,
            superseded_by_review_id=superseded_by_review_id,
            trigger_source=trigger_source,
            walkthrough=walkthrough,
            change_url=change_url,
            source_provider=source_provider,
            model_budget_bounds=model_budget_bounds,
            review_posture=review_posture,
            comment_guidance=comment_guidance,
            environment_coverage=environment_coverage,
            line_counts=line_counts,
            canonical_run_address_matches=canonical_run_address_matches,
            has_step_walkthrough=has_step_walkthrough,
            has_walkthrough=has_walkthrough,
            source_provider_host=source_provider_host,
            gitlab_overview_url=gitlab_overview_url,
        )

        customer_review_detail.additional_properties = d
        return customer_review_detail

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
