from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.incomplete_cause_type_0 import IncompleteCauseType0
from ..models.model_budget_bound import ModelBudgetBound
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.actor_view import ActorView
    from ..models.refresh_view import RefreshView
    from ..models.review_diff_stats import ReviewDiffStats


T = TypeVar("T", bound="ReviewSummary")


@_attrs_define
class ReviewSummary:
    """
    Attributes:
        assessment_count (int): How many environment checks this review has.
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
        status (str): The review's lifecycle status: `PENDING`, `RUNNING`, `COMPLETED`, `INCOMPLETE`, `FAILED`,
            `SUPERSEDED`, `STOPPED` or `EXCLUDED`.
        trigger_origin (str): Who asked for this review: `AUTOMATIC`, `COMMAND`, `RERUN`, `MANUAL`,
             or `UNKNOWN` for a trigger key this build does not recognise.
        audit_mode (None | str | Unset): The whole-repository review's mode, `CODE_ONLY` or `INFRASTRUCTURE_AWARE`,
             when this whole-repository review writes a report. Its findings
             are in that report, not in `finding_count` or the review's assessments.
             Null for every other review.
        completed_at (datetime.datetime | None | Unset): When the review reached a terminal status. Absent while it is
            still pending or running.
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
        head_commit_sha (None | str | Unset): The head commit this review is pinned to. For a patch review, the
             revision ID Proofline derives from its base commit and patch digest,
             which is not a commit. Absent when the review recorded none.
        head_commit_url (None | str | Unset): Link to the exact reviewed commit on the recorded host, even if the branch
            has moved. Null
             for a patch or when the commit cannot be linked.
        incomplete_causes (list[IncompleteCauseType0 | Literal['UNKNOWN'] | str] | Unset): Why an `INCOMPLETE` review
            ended incomplete, as its incomplete
             assessments recorded it, in name order. `UNKNOWN` alone when none
             recorded a cause. Absent for every other status, and on reads other
             than the reviews list and a single review.
        merge_group_pull_request_numbers (list[int] | Unset): For a `MERGE_GROUP` review, the pull requests GitHub
            queued in the
             group, in number order. Absent for every other kind, and until
             Proofline has read the group's members.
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
        run_number (int | None | Unset): One-based run number for this pull request or merge request in its repository.
             A rerun gets a new number. Null for an unnumbered review.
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
        line_counts (None | ReviewDiffStats | Unset): Line totals from the listed review's complete pinned comparison.
        source_provider_host (None | str | Unset): Host the repository is recorded on: `github.com`, a GitHub Enterprise
            Server host or a
             GitLab host. Pair it with `source_provider` for provider wording and links. Null when no
             host is recorded.
    """

    assessment_count: int
    created_at: datetime.datetime
    environment_display_names: list[str]
    finding_count: int
    id: UUID
    kind: str
    public_key: str
    publication: str
    status: str
    trigger_origin: str
    audit_mode: None | str | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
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
    head_commit_sha: None | str | Unset = UNSET
    head_commit_url: None | str | Unset = UNSET
    incomplete_causes: list[IncompleteCauseType0 | Literal["UNKNOWN"] | str] | Unset = UNSET
    merge_group_pull_request_numbers: list[int] | Unset = UNSET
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
    refresh: None | RefreshView | Unset = UNSET
    repository_full_name: None | str | Unset = UNSET
    repository_id: None | Unset | UUID = UNSET
    repository_name: None | str | Unset = UNSET
    repository_url: None | str | Unset = UNSET
    requested_by: ActorView | None | Unset = UNSET
    run_number: int | None | Unset = UNSET
    change_url: None | str | Unset = UNSET
    source_provider: None | str | Unset = UNSET
    model_budget_bounds: list[ModelBudgetBound] | Unset = UNSET
    line_counts: None | ReviewDiffStats | Unset = UNSET
    source_provider_host: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.actor_view import ActorView  # noqa: PLC0415
        from ..models.refresh_view import RefreshView  # noqa: PLC0415
        from ..models.review_diff_stats import ReviewDiffStats  # noqa: PLC0415

        assessment_count = self.assessment_count

        created_at = self.created_at.isoformat()

        environment_display_names = self.environment_display_names

        finding_count = self.finding_count

        id = str(self.id)

        kind = self.kind

        public_key = self.public_key

        publication = self.publication

        status = self.status

        trigger_origin = self.trigger_origin

        audit_mode: None | str | Unset
        if isinstance(self.audit_mode, Unset):
            audit_mode = UNSET
        else:
            audit_mode = self.audit_mode

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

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

        merge_group_pull_request_numbers: list[int] | Unset = UNSET
        if not isinstance(self.merge_group_pull_request_numbers, Unset):
            merge_group_pull_request_numbers = self.merge_group_pull_request_numbers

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

        run_number: int | None | Unset
        if isinstance(self.run_number, Unset):
            run_number = UNSET
        else:
            run_number = self.run_number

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

        line_counts: dict[str, Any] | None | Unset
        if isinstance(self.line_counts, Unset):
            line_counts = UNSET
        elif isinstance(self.line_counts, ReviewDiffStats):
            line_counts = self.line_counts.to_dict()
        else:
            line_counts = self.line_counts

        source_provider_host: None | str | Unset
        if isinstance(self.source_provider_host, Unset):
            source_provider_host = UNSET
        else:
            source_provider_host = self.source_provider_host

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "assessment_count": assessment_count,
                "created_at": created_at,
                "environment_display_names": environment_display_names,
                "finding_count": finding_count,
                "id": id,
                "kind": kind,
                "public_key": public_key,
                "publication": publication,
                "status": status,
                "trigger_origin": trigger_origin,
            }
        )
        if audit_mode is not UNSET:
            field_dict["audit_mode"] = audit_mode
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at
        if counted_incomplete_causes is not UNSET:
            field_dict["counted_incomplete_causes"] = counted_incomplete_causes
        if current_head_commit_sha is not UNSET:
            field_dict["current_head_commit_sha"] = current_head_commit_sha
        if head_commit_sha is not UNSET:
            field_dict["head_commit_sha"] = head_commit_sha
        if head_commit_url is not UNSET:
            field_dict["head_commit_url"] = head_commit_url
        if incomplete_causes is not UNSET:
            field_dict["incomplete_causes"] = incomplete_causes
        if merge_group_pull_request_numbers is not UNSET:
            field_dict["merge_group_pull_request_numbers"] = merge_group_pull_request_numbers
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
        if run_number is not UNSET:
            field_dict["run_number"] = run_number
        if change_url is not UNSET:
            field_dict["change_url"] = change_url
        if source_provider is not UNSET:
            field_dict["source_provider"] = source_provider
        if model_budget_bounds is not UNSET:
            field_dict["model_budget_bounds"] = model_budget_bounds
        if line_counts is not UNSET:
            field_dict["line_counts"] = line_counts
        if source_provider_host is not UNSET:
            field_dict["source_provider_host"] = source_provider_host

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.actor_view import ActorView  # noqa: PLC0415
        from ..models.refresh_view import RefreshView  # noqa: PLC0415
        from ..models.review_diff_stats import ReviewDiffStats  # noqa: PLC0415

        d = dict(src_dict)
        assessment_count = d.pop("assessment_count")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        environment_display_names = cast(list[str], d.pop("environment_display_names"))

        finding_count = d.pop("finding_count")

        id = UUID(d.pop("id"))

        kind = d.pop("kind")

        public_key = d.pop("public_key")

        publication = d.pop("publication")

        status = d.pop("status")

        trigger_origin = d.pop("trigger_origin")

        def _parse_audit_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        audit_mode = _parse_audit_mode(d.pop("audit_mode", UNSET))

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

        merge_group_pull_request_numbers = cast(
            list[int], d.pop("merge_group_pull_request_numbers", UNSET)
        )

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

        def _parse_run_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        run_number = _parse_run_number(d.pop("run_number", UNSET))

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

        def _parse_source_provider_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_provider_host = _parse_source_provider_host(d.pop("source_provider_host", UNSET))

        review_summary = cls(
            assessment_count=assessment_count,
            created_at=created_at,
            environment_display_names=environment_display_names,
            finding_count=finding_count,
            id=id,
            kind=kind,
            public_key=public_key,
            publication=publication,
            status=status,
            trigger_origin=trigger_origin,
            audit_mode=audit_mode,
            completed_at=completed_at,
            counted_incomplete_causes=counted_incomplete_causes,
            current_head_commit_sha=current_head_commit_sha,
            head_commit_sha=head_commit_sha,
            head_commit_url=head_commit_url,
            incomplete_causes=incomplete_causes,
            merge_group_pull_request_numbers=merge_group_pull_request_numbers,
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
            refresh=refresh,
            repository_full_name=repository_full_name,
            repository_id=repository_id,
            repository_name=repository_name,
            repository_url=repository_url,
            requested_by=requested_by,
            run_number=run_number,
            change_url=change_url,
            source_provider=source_provider,
            model_budget_bounds=model_budget_bounds,
            line_counts=line_counts,
            source_provider_host=source_provider_host,
        )

        review_summary.additional_properties = d
        return review_summary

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
