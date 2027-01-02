"""Small sync and async facades over the generated review operations."""

from __future__ import annotations

import math
from base64 import urlsafe_b64encode
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from datetime import timedelta
from string import hexdigits
from time import sleep
from types import TracebackType
from typing import Any, Literal, Self, TypedDict, TypeVar, Unpack, cast, get_args
from urllib.parse import quote
from uuid import UUID, uuid4

import httpx2
from anyio import sleep as async_sleep
from pydantic import SecretStr

from . import _transport, notifications
from ._frames import guard_public_methods
from ._generated.api.default import (
    get_agent_session,
    get_agent_session_prompt,
    get_assessment,
    get_deployment_review,
    get_finding,
    get_finding_fix_prompt,
    get_pull_request_review,
    get_review,
    get_review_guidance,
    get_review_routing,
    list_pull_request_reviews,
    list_repositories,
    list_reviews,
    request_commit_review,
    request_file_review,
    request_patch_review,
    request_pull_review,
    rerun_review,
    start_agent_session,
    stop_review,
    upload_coverage_reports,
)
from ._generated.api.operations import AsyncOperations, Operations
from ._generated.client import AuthenticatedClient
from ._generated.models.agent_session import AgentSession
from ._generated.models.agent_session_prompt_type_0 import AgentSessionPromptType0
from ._generated.models.agent_session_prompt_type_1 import AgentSessionPromptType1
from ._generated.models.commit_review_request import CommitReviewRequest
from ._generated.models.commit_review_response import CommitReviewResponse
from ._generated.models.coverage_upload_request import CoverageUploadRequest
from ._generated.models.coverage_upload_response import CoverageUploadResponse
from ._generated.models.customer_assessment_detail import CustomerAssessmentDetail
from ._generated.models.customer_finding import CustomerFinding
from ._generated.models.customer_review_detail import CustomerReviewDetail
from ._generated.models.file_review_request import FileReviewRequest
from ._generated.models.file_review_response import FileReviewResponse
from ._generated.models.finding_fix_prompt_type_0 import FindingFixPromptType0
from ._generated.models.finding_fix_prompt_type_1 import FindingFixPromptType1
from ._generated.models.patch_review_request import PatchReviewRequest
from ._generated.models.patch_review_response import PatchReviewResponse
from ._generated.models.recheck_result import RecheckResult
from ._generated.models.repository_guidance import RepositoryGuidance
from ._generated.models.repository_names import RepositoryNames
from ._generated.models.rerun_response import RerunResponse
from ._generated.models.review_page import ReviewPage
from ._generated.models.review_routing_view_type_0 import ReviewRoutingViewType0
from ._generated.models.review_routing_view_type_1 import ReviewRoutingViewType1
from ._generated.models.review_routing_view_type_2 import ReviewRoutingViewType2
from ._generated.models.review_summary import ReviewSummary
from ._generated.models.run_now_request import RunNowRequest
from ._generated.models.run_now_response import RunNowResponse
from ._generated.models.start_session import StartSession
from ._generated.models.stop_response import StopResponse
from ._generated.types import UNSET, Response, Unset
from ._mcp import AsyncMcpClient, McpClient
from ._transport import ProoflineError, path_uuid, validate_path_number
from .exports import (
    _FRACTION,
    _NAIVE_INSTANT,
    _RFC3339,
    ExportDataset,
    ExportFormat,
    ExportGroupBy,
    ExportPage,
    _export_cursor,
    _parse_export_instant,
    decode_export,
)
from .fixes import AsyncFixesClient, FixesClient
from .knowledge import AsyncKnowledgeClient, KnowledgeClient
from .notifications import NotificationDefaultUpdate, NotificationKind
from .outcomes import RecheckOutcome, RecheckStatus, ReviewOutcome, outcome, text

T = TypeVar("T")
AgentSessionPrompt = AgentSessionPromptType0 | AgentSessionPromptType1
_AgentSessionPromptModels = tuple[type[AgentSessionPromptType0], type[AgentSessionPromptType1]]
_AGENT_SESSION_PROMPT_MODELS: _AgentSessionPromptModels = (
    AgentSessionPromptType0,
    AgentSessionPromptType1,
)
FindingFixPrompt = FindingFixPromptType0 | FindingFixPromptType1
_FindingFixPromptModels = tuple[type[FindingFixPromptType0], type[FindingFixPromptType1]]
_FINDING_FIX_PROMPT_MODELS: _FindingFixPromptModels = (
    FindingFixPromptType0,
    FindingFixPromptType1,
)
ReviewRoutingView = ReviewRoutingViewType0 | ReviewRoutingViewType1 | ReviewRoutingViewType2
_ReviewRoutingModels = tuple[
    type[ReviewRoutingViewType0],
    type[ReviewRoutingViewType1],
    type[ReviewRoutingViewType2],
]
_REVIEW_ROUTING_MODELS: _ReviewRoutingModels = (
    ReviewRoutingViewType0,
    ReviewRoutingViewType1,
    ReviewRoutingViewType2,
)


class ReviewFilters(TypedDict, total=False):
    attention: str | None
    audits: str | None
    author: str | None
    cursor: str | None
    environment: UUID | None
    exclude_status: str | None
    findings: str | None
    include_filters: bool | None
    kind: str | None
    limit: int | None
    merge_request_title: str | None
    query: str | None
    repository: UUID | None
    search: str | None
    status: str | None
    weekly_runs: bool | None


def _decoded(
    response: Response[Any],
    expected: type[T] | _ReviewRoutingModels | _FindingFixPromptModels | _AgentSessionPromptModels,
) -> T:
    if not isinstance(response.parsed, expected):
        raise _transport.invalid_response()
    return cast(T, response.parsed)


def _finite_seconds(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _configuration(
    token: str | SecretStr | None, base_url: str, timeout: float
) -> AuthenticatedClient:
    if not _finite_seconds(timeout) or timeout <= 0:
        raise ValueError("The HTTP timeout must be a finite positive number of seconds.")
    return AuthenticatedClient(
        base_url=_transport.base_url(base_url),
        token=_transport.token_value(token),
        timeout=httpx2.Timeout(timeout),
    )


def _review_url(base_url: str, organization_id: UUID, review_id: UUID) -> str:
    def compact(value: UUID) -> str:
        return urlsafe_b64encode(value.bytes).rstrip(b"=").decode("ascii")

    return f"{base_url}/orgs/by-id/{compact(organization_id)}/reviews/{compact(review_id)}"


def _ascii_control(character: str) -> bool:
    return ord(character) < 32 or ord(character) == 127


def _review_coordinate(field: str, value: object) -> None:
    if (
        not isinstance(value, str)
        or not value.strip()
        or value in (".", "..")
        or any(_ascii_control(c) for c in value)
    ):
        raise ValueError(
            f"{field} must be a nonblank string without ASCII control characters "
            "and cannot be '.' or '..'."
        )
    if field == "repository" and "/" in value:
        raise ValueError(
            "Pass the leaf repository name without an owner or group (no '/'). "
            "If GitLab subgroups share a project name, use "
            'filters={"repository": repository_id} on list_pull_request_reviews '
            "or call get_review with the review ID."
        )


def _review_filters(filters: ReviewFilters | None) -> ReviewFilters:
    """Return a validated copy, so the caller's filters stay unchanged."""
    if filters is None:
        return {}
    cursor = filters.get("cursor")
    if cursor is not None and (
        not isinstance(cursor, str)
        or not cursor
        or any(c.isspace() or _ascii_control(c) for c in cursor)
    ):
        raise ValueError("cursor must be a nonempty string without whitespace or ASCII controls.")
    limit = filters.get("limit")
    if limit is not None:
        validate_path_number("limit", limit, maximum=100)
    checked = filters.copy()
    repository = filters.get("repository")
    if repository is not None:
        checked["repository"] = path_uuid("repository", repository)
    environment = filters.get("environment")
    if environment is not None:
        checked["environment"] = path_uuid("environment", environment)
    return checked


def _page_limits(page_size: int, max_pages: int, max_items: int) -> None:
    for value, maximum in ((page_size, 100), (max_pages, 1_000), (max_items, 100_000)):
        if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= maximum:
            raise ValueError(
                "Pagination requires page_size 1..100, max_pages 1..1000, max_items 1..100000."
            )


def _head_commit(value: str | None) -> None:
    # Only a full SHA names one exact commit; a branch or an abbreviation does not.
    if value is not None and (
        not isinstance(value, str)
        or len(value) not in (40, 64)
        or any(character not in hexdigits for character in value)
    ):
        raise ValueError("The head commit must be a full 40 or 64 character hexadecimal SHA.")


_RECHECK_SUBJECTS = frozenset(("evidence", "finding", "fix"))
_TERMINAL_RECHECK_OUTCOMES: dict[object, RecheckStatus] = {
    "found": "found",
    "not_found": "not_found",
    "not_established": "not_established",
}


def _select_recheck(
    rechecks: list[RecheckResult],
    subject: str,
    subject_id: UUID,
    commit_sha: str | None,
) -> RecheckResult | None:
    target_sha = commit_sha.lower() if commit_sha is not None else None
    for item in rechecks:
        if item.subject != subject or item.subject_id != subject_id:
            continue
        if target_sha is not None and item.commit_sha.lower() != target_sha:
            continue
        return item
    return None


def _next_cursor(page: ReviewPage, seen: set[str]) -> str | None:
    if not isinstance(page.truncated, bool):
        raise _transport.invalid_response()
    if not page.truncated:
        if isinstance(page.next_cursor, str) and page.next_cursor:
            raise _transport.invalid_response()
        return None
    cursor = page.next_cursor
    if not isinstance(cursor, str) or not cursor or cursor in seen:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The review page has no new continuation cursor.",
        )
    seen.add(cursor)
    return cursor


_LOST_CONNECTION = "urn:proofline:sdk:transport-unavailable"
_LOST_CONNECTION_LIMIT = 3


def _read_again(error: ProoflineError, timeout: float, lost: int) -> bool:
    # A review read can be repeated, so a lost connection is polled again while
    # the wait has budget. A few in a row are tolerated; a persistent failure,
    # such as a host that never resolves, still raises.
    return timeout > 0 and error.type == _LOST_CONNECTION and lost < _LOST_CONNECTION_LIMIT


def _retry_after(error: ProoflineError) -> float:
    # The next read waits at least as long as a cut-off 429 or 503 asked.
    if isinstance(error, _transport.RetryableBodyLost) and error.retry_after is not None:
        return error.retry_after
    return 0.0


def _pagination_limit(detail: str) -> ProoflineError:
    return ProoflineError(0, "urn:proofline:sdk:pagination-limit", detail)


def _review_item_limit(max_items: int) -> ProoflineError:
    return _pagination_limit(
        f"Review pagination stopped at max_items={max_items} with more reviews remaining."
    )


def _review_page_limit(max_pages: int) -> ProoflineError:
    return _pagination_limit(
        f"Review pagination stopped at max_pages={max_pages} with more pages remaining."
    )


def _export_pages_exhausted(max_pages: int) -> ProoflineError:
    return _pagination_limit(
        f"Export pagination stopped at max_pages={max_pages} with a cursor remaining; "
        "pass the last page's next_cursor as cursor= to resume."
    )


def _export_page_limit(max_pages: int) -> None:
    if isinstance(max_pages, bool) or not isinstance(max_pages, int) or not 1 <= max_pages <= 1_000:
        raise ValueError("Export pagination requires max_pages 1..1000.")


# Kept on proofline.client for backwards compatibility with existing module imports.
RFC3339 = _RFC3339
NAIVE_INSTANT = _NAIVE_INSTANT
FRACTION = _FRACTION


def _export_dataset(dataset: str) -> None:
    datasets = get_args(ExportDataset)
    if dataset not in datasets:
        raise ValueError(f"Unknown export dataset {dataset!r}. Use one of: {', '.join(datasets)}.")


def _export_group_by(dataset: ExportDataset, group_by: str) -> None:
    if dataset != "finding_outcomes":
        raise ValueError("group_by is only supported for finding_outcomes.")
    groups = get_args(ExportGroupBy)
    if group_by not in groups:
        raise ValueError(f"Unknown export group_by {group_by!r}. Use one of: {', '.join(groups)}.")


def _export_window(from_time: str, to_time: str) -> None:
    start, start_nanos = _parse_export_instant(from_time, "from")
    end, end_nanos = _parse_export_instant(to_time, "to")
    if end < start or (end == start and end_nanos <= start_nanos):
        raise ValueError("Export windows must end after they start.")
    span_micros = (end - start) // timedelta(microseconds=1)
    span_nanos = span_micros * 1_000 + end_nanos - start_nanos
    if span_nanos > 31 * 86_400 * 1_000_000_000:
        raise ValueError("Export windows cover at most 31 days.")


def _export_next_cursor(page: ExportPage, seen: set[str]) -> str | None:
    cursor = page.next_cursor
    if cursor is None:
        return None
    if not cursor or cursor in seen:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The export page has no new continuation cursor.",
        )
    try:
        _export_cursor(cursor)
    except ValueError:
        raise ProoflineError(
            0,
            "urn:proofline:sdk:invalid-pagination",
            "The export page has a malformed continuation cursor.",
        ) from None
    seen.add(cursor)
    return cursor


@guard_public_methods
class ProoflineClient(Operations):
    """Synchronous typed HTTP operations.

    Name resolution, connection, TLS and socket operations stop at the configured
    HTTP timeout and at a wait deadline.
    """

    @_transport.warn_ignored_base_url
    def __init__(
        self,
        token: str | SecretStr | None = None,
        *,
        base_url: str = "https://proofline.sh",
        timeout: float = 30,
    ) -> None:
        self._api = _configuration(token, base_url, timeout)
        self._base_url = _transport.base_url(base_url)
        self._http = httpx2.Client(
            base_url=self._base_url,
            auth=_transport.BearerAuth(self._api.token),
            headers={
                "User-Agent": f"proofline-python/{_transport.VERSION}",
                "Accept-Encoding": "identity",
            },
            timeout=httpx2.Timeout(timeout),
            follow_redirects=False,
            trust_env=False,
            transport=_transport.RetryTransport(self._api.token, timeout),
        )
        self._api.set_httpx_client(self._http)
        self.mcp = McpClient(self._http)
        self.knowledge = KnowledgeClient(self._http)
        self.fixes = FixesClient(self._http)

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()

    def _call(
        self,
        operation: Callable[..., Response[Any]],
        expected: type[T]
        | _ReviewRoutingModels
        | _FindingFixPromptModels
        | _AgentSessionPromptModels,
        *args: object,
        **kwargs: object,
    ) -> T:
        with _transport.operation_errors():
            return _decoded(operation(*args, client=self._api, **kwargs), expected)

    def export_reviews(
        self,
        organization_id: UUID | str,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: ExportGroupBy | None = None,
    ) -> ExportPage:
        """Read one export page. Pass ``next_cursor`` as ``cursor`` and keep the same filters.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _export_dataset(dataset)
        if format not in ("csv", "ndjson"):
            raise ValueError("Export format must be csv or ndjson.")
        _export_window(from_time, to_time)
        params = {"from": from_time, "to": to_time, "format": format}
        if cursor is not None:
            _export_cursor(cursor)
            params["cursor"] = cursor
        if group_by is not None:
            _export_group_by(dataset, group_by)
            params["group_by"] = group_by
        try:
            response = self._http.get(
                f"/api/v1/organizations/{organization_id}/exports/{dataset}",
                params=params,
                headers={"Accept": "text/csv" if format == "csv" else "application/x-ndjson"},
            )
            return decode_export(response, format, dataset)
        except httpx2.HTTPError as error:
            raise _transport.network_error(error) from None

    def iter_export_pages(
        self,
        organization_id: UUID | str,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: ExportGroupBy | None = None,
        max_pages: int = 100,
    ) -> Iterator[ExportPage]:
        """Follow an export's cursors to stream its pages.

        The iterator raises an error if a cursor repeats or if a cursor remains after
        ``max_pages`` pages.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        _export_page_limit(max_pages)
        if cursor is not None:
            _export_cursor(cursor)
        seen = {cursor} if cursor is not None else set()
        for _ in range(max_pages):
            page = self.export_reviews(
                organization_id,
                dataset,
                from_time=from_time,
                to_time=to_time,
                format=format,
                cursor=cursor,
                group_by=group_by,
            )
            cursor = _export_next_cursor(page, seen)
            yield page
            if cursor is None:
                return
        raise _export_pages_exhausted(max_pages)

    def list_reviews(self, organization_id: UUID, **filters: Unpack[ReviewFilters]) -> ReviewPage:
        organization_id = path_uuid("organization_id", organization_id)
        filters = _review_filters(filters)
        return self._call(list_reviews.sync_detailed, ReviewPage, organization_id, **filters)

    def list_pull_request_reviews(
        self,
        organization_id: UUID,
        repository: str,
        pull_request_number: int,
        *,
        filters: ReviewFilters | None = None,
    ) -> ReviewPage:
        """List reviews by leaf repository name. Omit the owner or group.

        If GitLab subgroups share a project name, pass ``filters={"repository": repository_id}``.
        Get the ID from ``resolve_source_repository`` using the registered host and full path,
        for example ``host="git.corp.example:8443/gitlab"`` and ``full_name="group/sub/project"``.
        A slash in ``repository`` raises ``ValueError`` before the request.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        validate_path_number("pull_request_number", pull_request_number)
        params = dict(_review_filters(filters))
        params["repository_query"] = params.pop("repository", None)
        return self._call(
            list_pull_request_reviews.sync_detailed,
            ReviewPage,
            organization_id,
            repository,
            pull_request_number,
            **params,
        )

    def get_pull_request_review(
        self, organization_id: UUID, repository: str, pull_request_number: int, run_number: int
    ) -> CustomerReviewDetail:
        """Get a run by leaf repository name. Omit the owner or group.

        A slash in ``repository`` raises ``ValueError`` before the request. If GitLab subgroups
        share a project name, filter ``list_pull_request_reviews`` by repository ID and call
        ``get_review`` with the review ID.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        validate_path_number("pull_request_number", pull_request_number)
        validate_path_number("run_number", run_number)
        return self._call(
            get_pull_request_review.sync_detailed,
            CustomerReviewDetail,
            organization_id,
            repository,
            pull_request_number,
            run_number,
        )

    def get_deployment_review(self, organization_id: UUID, public_key: str) -> CustomerReviewDetail:
        organization_id = path_uuid("organization_id", organization_id)
        _review_coordinate("public_key", public_key)
        return self._call(
            get_deployment_review.sync_detailed, CustomerReviewDetail, organization_id, public_key
        )

    def get_review(self, organization_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return self._call(
            get_review.sync_detailed, CustomerReviewDetail, organization_id, review_id
        )

    def get_review_routing(self, organization_id: UUID, review_id: UUID) -> ReviewRoutingView:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return self._call(
            get_review_routing.sync_detailed,
            _REVIEW_ROUTING_MODELS,
            organization_id,
            review_id,
        )

    def get_assessment(
        self, organization_id: UUID, review_id: UUID, assessment_id: UUID
    ) -> CustomerAssessmentDetail:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        assessment_id = path_uuid("assessment_id", assessment_id)
        return self._call(
            get_assessment.sync_detailed,
            CustomerAssessmentDetail,
            organization_id,
            review_id,
            assessment_id,
        )

    def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return self._call(get_finding.sync_detailed, CustomerFinding, organization_id, finding_id)

    def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        organization_id = path_uuid("organization_id", organization_id)
        session_id = path_uuid("session_id", session_id)
        return self._call(
            get_agent_session.sync_detailed, AgentSession, organization_id, session_id
        )

    def get_agent_session_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> AgentSessionPrompt:
        """Get the prompt for a coding agent to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return self._call(
            get_agent_session_prompt.sync_detailed,
            _AGENT_SESSION_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    def start_agent_session(
        self, organization_id: UUID, finding_id: UUID, *, body: StartSession
    ) -> AgentSession:
        """Start a coding agent session to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return self._call(
            start_agent_session.sync_detailed, AgentSession, organization_id, finding_id, body=body
        )

    def get_finding_fix_prompt(self, organization_id: UUID, finding_id: UUID) -> FindingFixPrompt:
        """Get a prompt to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return self._call(
            get_finding_fix_prompt.sync_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    def get_review_guidance(self, organization_id: UUID, repository_id: UUID) -> RepositoryGuidance:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return self._call(
            get_review_guidance.sync_detailed, RepositoryGuidance, organization_id, repository_id
        )

    def list_repositories(self, organization_id: UUID) -> RepositoryNames:
        organization_id = path_uuid("organization_id", organization_id)
        return self._call(list_repositories.sync_detailed, RepositoryNames, organization_id)

    def request_review(
        self,
        organization_id: UUID,
        repository_id: UUID,
        pull_request_number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        validate_path_number("pull_request_number", pull_request_number)
        return self._call(
            request_pull_review.sync_detailed,
            RunNowResponse,
            organization_id,
            repository_id,
            pull_request_number,
            body=body,
        )

    def request_patch_review(
        self, organization_id: UUID, repository_id: UUID, *, body: PatchReviewRequest
    ) -> PatchReviewResponse:
        """Request a patch review.

        Supplying ``verify_finding_ids`` requires the Fixes private beta. Without access,
        the API returns 403 ``private_beta_required`` for that request.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return self._call(
            request_patch_review.sync_detailed,
            PatchReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def upload_coverage_reports(
        self, organization_id: UUID, repository_id: UUID, *, body: CoverageUploadRequest
    ) -> CoverageUploadResponse:
        """Upload coverage reports.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return self._call(
            upload_coverage_reports.sync_detailed,
            CoverageUploadResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def request_file_review(
        self, organization_id: UUID, repository_id: UUID, *, body: FileReviewRequest
    ) -> FileReviewResponse:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return self._call(
            request_file_review.sync_detailed,
            FileReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return self._call(stop_review.sync_detailed, StopResponse, organization_id, review_id)

    def request_commit_review(
        self, organization_id: UUID, repository_id: UUID, *, body: CommitReviewRequest
    ) -> CommitReviewResponse:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return self._call(
            request_commit_review.sync_detailed,
            CommitReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return self._call(rerun_review.sync_detailed, RerunResponse, organization_id, review_id)

    def iter_reviews(
        self,
        organization_id: UUID,
        *,
        page_size: int = 100,
        max_pages: int = 100,
        max_items: int = 10_000,
        filters: ReviewFilters | None = None,
    ) -> Iterator[ReviewSummary]:
        organization_id = path_uuid("organization_id", organization_id)
        params = _review_filters(filters)
        _page_limits(page_size, max_pages, max_items)
        params["limit"] = page_size
        seen: set[str] = set()
        cursor = params.get("cursor")
        if cursor:
            seen.add(cursor)
        count = 0
        for _ in range(max_pages):
            page = self.list_reviews(organization_id, **params)
            for item in page.items:
                if count == max_items:
                    raise _review_item_limit(max_items)
                yield item
                count += 1
            cursor = _next_cursor(page, seen)
            if cursor is None:
                return
            params["cursor"] = cursor
        raise _review_page_limit(max_pages)

    def wait_for_review(
        self,
        organization_id: UUID | str,
        review_id: UUID | str,
        *,
        timeout: float = 300,
        head_commit_sha: str | None = None,
    ) -> ReviewOutcome:
        """Wait for recorded review completion or return TIMED_OUT.

        A name lookup still running at the deadline returns TIMED_OUT; it never
        reports completion.

        head_commit_sha holds the outcome to that commit. A review pinned to
        another head ends the wait on that read and is never COMPLETED.

        A read whose connection is lost is repeated at the next poll, up to three
        times in a row; a fourth raises ProoflineError with type
        urn:proofline:sdk:transport-unavailable. A lost 429 or 503 body keeps its
        Retry-After: the next read waits at least that long, and a Retry-After
        that would reach the deadline returns TIMED_OUT. A wait with timeout=0
        reads once.
        """

        if not _finite_seconds(timeout) or timeout < 0:
            raise ValueError("The review timeout must be a finite nonnegative number of seconds.")
        _head_commit(head_commit_sha)
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        url = _review_url(self._base_url, organization_id, review_id)
        last: CustomerReviewDetail | None = None
        interval = 5.0
        lost = 0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = self.get_review(organization_id, review_id)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if (
                        timeout > 0
                        and error.type == "urn:proofline:sdk:timeout"
                        and (_transport.remaining() or 0) <= 0.001
                    ):
                        break
                    if not _read_again(error, timeout, lost):
                        raise
                    lost += 1
                    hold = _retry_after(error)
                else:
                    lost = 0
                    hold = 0.0
                    result = outcome(
                        last, url, review_id=review_id, head_commit_sha=head_commit_sha
                    )
                    if result is not None:
                        return result
                budget = _transport.remaining()
                # A Retry-After that reaches the deadline ends the wait without sleeping.
                if timeout == 0 or not budget or hold >= budget:
                    break
                sleep(min(max(interval, hold), budget))
                interval = min(60, interval * 2)
            timed_out = outcome(
                last, url, "TIMED_OUT", review_id=review_id, head_commit_sha=head_commit_sha
            )
            return timed_out or ReviewOutcome("TIMED_OUT", url)

    def wait_for_recheck(
        self,
        organization_id: UUID | str,
        subject: Literal["evidence", "finding", "fix"],
        subject_id: UUID | str,
        *,
        timeout: float = 300,
        commit_sha: str | None = None,
    ) -> RecheckOutcome:
        """Wait for a finding, fix, or evidence re-check to settle or return timed_out.

        A read whose connection is lost is repeated at the next poll, up to three
        times in a row; a fourth raises ProoflineError with type
        urn:proofline:sdk:transport-unavailable. A lost 429 or 503 body keeps its
        Retry-After: the next read waits at least that long, and a Retry-After
        that would reach the deadline returns timed_out. A wait with timeout=0
        reads once.
        """

        if not _finite_seconds(timeout) or timeout < 0:
            raise ValueError("The re-check timeout must be a finite nonnegative number of seconds.")
        if subject not in _RECHECK_SUBJECTS:
            raise ValueError("The re-check subject must be 'evidence', 'finding', or 'fix'.")
        _head_commit(commit_sha)
        organization_id = path_uuid("organization_id", organization_id)
        subject_id = path_uuid("subject_id", subject_id)
        last: RecheckResult | None = None
        interval = 5.0
        lost = 0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    page = self.list_rechecks(organization_id, id=subject_id, subject=subject)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if (
                        timeout > 0
                        and error.type == "urn:proofline:sdk:timeout"
                        and (_transport.remaining() or 0) <= 0.001
                    ):
                        break
                    if not _read_again(error, timeout, lost):
                        raise
                    lost += 1
                    hold = _retry_after(error)
                else:
                    lost = 0
                    hold = 0.0
                    match = _select_recheck(page.rechecks, subject, subject_id, commit_sha)
                    if match is not None:
                        last = match
                        status = _TERMINAL_RECHECK_OUTCOMES.get(match.outcome)
                        if status is not None:
                            return RecheckOutcome(status, match, text(match.reason))
                budget = _transport.remaining()
                # A Retry-After that reaches the deadline ends the wait without sleeping.
                if timeout == 0 or not budget or hold >= budget:
                    break
                sleep(min(max(interval, hold), budget))
                interval = min(60, interval * 2)
            if last is None:
                return RecheckOutcome("timed_out", None, "No matching re-check was recorded.")
            return RecheckOutcome("timed_out", last, text(last.reason))

    def update_notification_default(
        self,
        organization_id: UUID,
        kind: NotificationKind,
        enabled: bool | None,
        *,
        max_conflicts: int = 3,
        max_retries: int = 2,
    ) -> NotificationDefaultUpdate:
        """Converge one organization inbox notification default on ``enabled``.

        Reads the current defaults and their strong ETag, skipping the write
        when ``kind`` already has ``enabled`` saved (or is already cleared when
        ``enabled`` is None). Otherwise sends ``PATCH`` with ``If-Match`` and a
        fresh UUIDv4 ``Idempotency-Key``.

        A 412 means another writer changed the defaults first: the defaults are
        re-read and checked again, up to ``max_conflicts`` times. A write whose
        outcome is undecided (429, 502, 503, 504, or a transport/timeout error)
        is resent with the identical ``Idempotency-Key`` and ``If-Match``, up
        to ``max_retries`` times.
        """

        canonical_kind, desired, patch, conflict_limit, retry_limit = (
            notifications.validate_request(
                organization_id, kind, enabled, max_conflicts, max_retries
            )
        )
        conflicts = 0
        while True:
            current = self.get_notification_defaults(organization_id)
            unchanged, if_match = notifications.converged_result(
                current, canonical_kind, desired, conflicts
            )
            if unchanged is not None:
                return unchanged
            key = str(uuid4())
            retry = 0
            while True:
                try:
                    updated = self.patch_notification_defaults(
                        organization_id,
                        body=patch,
                        if_match=if_match,
                        idempotency_key=key,
                    )
                except _transport.RetryDeadlineExceeded:
                    raise
                except ProoflineError as error:
                    if notifications.undecided(error) and retry < retry_limit:
                        sleep(notifications.retry_delay(retry))
                        retry += 1
                        continue
                    if notifications.revision_mismatch(error) and conflicts < conflict_limit:
                        conflicts += 1
                        break
                    raise
                return notifications.written_result(updated, canonical_kind, desired, conflicts)


@guard_public_methods
class AsyncProoflineClient(AsyncOperations):
    @_transport.warn_ignored_base_url
    def __init__(
        self,
        token: str | SecretStr | None = None,
        *,
        base_url: str = "https://proofline.sh",
        timeout: float = 30,
    ) -> None:
        self._api = _configuration(token, base_url, timeout)
        self._base_url = _transport.base_url(base_url)
        self._http = httpx2.AsyncClient(
            base_url=self._base_url,
            auth=_transport.BearerAuth(self._api.token),
            headers={
                "User-Agent": f"proofline-python/{_transport.VERSION}",
                "Accept-Encoding": "identity",
            },
            timeout=httpx2.Timeout(timeout),
            follow_redirects=False,
            trust_env=False,
            transport=_transport.AsyncRetryTransport(self._api.token, timeout),
        )
        self._api.set_async_httpx_client(self._http)
        self.mcp = AsyncMcpClient(self._http)
        self.knowledge = AsyncKnowledgeClient(self._http)
        self.fixes = AsyncFixesClient(self._http)

    async def aclose(self) -> None:
        await self._http.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.aclose()

    async def _call(
        self,
        operation: Callable[..., Awaitable[Response[Any]]],
        expected: type[T]
        | _ReviewRoutingModels
        | _FindingFixPromptModels
        | _AgentSessionPromptModels,
        *args: object,
        **kwargs: object,
    ) -> T:
        with _transport.operation_errors():
            return _decoded(await operation(*args, client=self._api, **kwargs), expected)

    async def export_reviews(
        self,
        organization_id: UUID | str,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: ExportGroupBy | None = None,
    ) -> ExportPage:
        """Read one export page. Pass ``next_cursor`` as ``cursor`` and keep the same filters.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _export_dataset(dataset)
        if format not in ("csv", "ndjson"):
            raise ValueError("Export format must be csv or ndjson.")
        _export_window(from_time, to_time)
        params = {"from": from_time, "to": to_time, "format": format}
        if cursor is not None:
            _export_cursor(cursor)
            params["cursor"] = cursor
        if group_by is not None:
            _export_group_by(dataset, group_by)
            params["group_by"] = group_by
        try:
            response = await self._http.get(
                f"/api/v1/organizations/{organization_id}/exports/{dataset}",
                params=params,
                headers={"Accept": "text/csv" if format == "csv" else "application/x-ndjson"},
            )
            return decode_export(response, format, dataset)
        except httpx2.HTTPError as error:
            raise _transport.network_error(error) from None

    async def iter_export_pages(
        self,
        organization_id: UUID | str,
        dataset: ExportDataset,
        *,
        from_time: str,
        to_time: str,
        format: ExportFormat = "ndjson",
        cursor: str | None = None,
        group_by: ExportGroupBy | None = None,
        max_pages: int = 100,
    ) -> AsyncIterator[ExportPage]:
        """Follow an export's cursors to stream its pages.

        The iterator raises an error if a cursor repeats or if a cursor remains after
        ``max_pages`` pages.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        _export_page_limit(max_pages)
        if cursor is not None:
            _export_cursor(cursor)
        seen = {cursor} if cursor is not None else set()
        for _ in range(max_pages):
            page = await self.export_reviews(
                organization_id,
                dataset,
                from_time=from_time,
                to_time=to_time,
                format=format,
                cursor=cursor,
                group_by=group_by,
            )
            cursor = _export_next_cursor(page, seen)
            yield page
            if cursor is None:
                return
        raise _export_pages_exhausted(max_pages)

    async def list_reviews(
        self, organization_id: UUID, **filters: Unpack[ReviewFilters]
    ) -> ReviewPage:
        organization_id = path_uuid("organization_id", organization_id)
        filters = _review_filters(filters)
        return await self._call(
            list_reviews.asyncio_detailed, ReviewPage, organization_id, **filters
        )

    async def list_pull_request_reviews(
        self,
        organization_id: UUID,
        repository: str,
        pull_request_number: int,
        *,
        filters: ReviewFilters | None = None,
    ) -> ReviewPage:
        """List reviews by leaf repository name. Omit the owner or group.

        If GitLab subgroups share a project name, pass ``filters={"repository": repository_id}``.
        Get the ID from ``resolve_source_repository`` using the registered host and full path,
        for example ``host="git.corp.example:8443/gitlab"`` and ``full_name="group/sub/project"``.
        A slash in ``repository`` raises ``ValueError`` before the request.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        validate_path_number("pull_request_number", pull_request_number)
        params = dict(_review_filters(filters))
        params["repository_query"] = params.pop("repository", None)
        return await self._call(
            list_pull_request_reviews.asyncio_detailed,
            ReviewPage,
            organization_id,
            repository,
            pull_request_number,
            **params,
        )

    async def get_pull_request_review(
        self, organization_id: UUID, repository: str, pull_request_number: int, run_number: int
    ) -> CustomerReviewDetail:
        """Get a run by leaf repository name. Omit the owner or group.

        A slash in ``repository`` raises ``ValueError`` before the request. If GitLab subgroups
        share a project name, filter ``list_pull_request_reviews`` by repository ID and call
        ``get_review`` with the review ID.
        """
        organization_id = path_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        validate_path_number("pull_request_number", pull_request_number)
        validate_path_number("run_number", run_number)
        return await self._call(
            get_pull_request_review.asyncio_detailed,
            CustomerReviewDetail,
            organization_id,
            repository,
            pull_request_number,
            run_number,
        )

    async def get_deployment_review(
        self, organization_id: UUID, public_key: str
    ) -> CustomerReviewDetail:
        organization_id = path_uuid("organization_id", organization_id)
        _review_coordinate("public_key", public_key)
        return await self._call(
            get_deployment_review.asyncio_detailed,
            CustomerReviewDetail,
            organization_id,
            public_key,
        )

    async def get_review(self, organization_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return await self._call(
            get_review.asyncio_detailed, CustomerReviewDetail, organization_id, review_id
        )

    async def get_review_routing(self, organization_id: UUID, review_id: UUID) -> ReviewRoutingView:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return await self._call(
            get_review_routing.asyncio_detailed,
            _REVIEW_ROUTING_MODELS,
            organization_id,
            review_id,
        )

    async def get_assessment(
        self, organization_id: UUID, review_id: UUID, assessment_id: UUID
    ) -> CustomerAssessmentDetail:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        assessment_id = path_uuid("assessment_id", assessment_id)
        return await self._call(
            get_assessment.asyncio_detailed,
            CustomerAssessmentDetail,
            organization_id,
            review_id,
            assessment_id,
        )

    async def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            get_finding.asyncio_detailed, CustomerFinding, organization_id, finding_id
        )

    async def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        organization_id = path_uuid("organization_id", organization_id)
        session_id = path_uuid("session_id", session_id)
        return await self._call(
            get_agent_session.asyncio_detailed, AgentSession, organization_id, session_id
        )

    async def get_agent_session_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> AgentSessionPrompt:
        """Get the prompt for a coding agent to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            get_agent_session_prompt.asyncio_detailed,
            _AGENT_SESSION_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def start_agent_session(
        self, organization_id: UUID, finding_id: UUID, *, body: StartSession
    ) -> AgentSession:
        """Start a coding agent session to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            start_agent_session.asyncio_detailed,
            AgentSession,
            organization_id,
            finding_id,
            body=body,
        )

    async def get_finding_fix_prompt(
        self, organization_id: UUID, finding_id: UUID
    ) -> FindingFixPrompt:
        """Get a prompt to fix a finding.

        This requires the Fixes private beta. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        finding_id = path_uuid("finding_id", finding_id)
        return await self._call(
            get_finding_fix_prompt.asyncio_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def get_review_guidance(
        self, organization_id: UUID, repository_id: UUID
    ) -> RepositoryGuidance:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return await self._call(
            get_review_guidance.asyncio_detailed, RepositoryGuidance, organization_id, repository_id
        )

    async def list_repositories(self, organization_id: UUID) -> RepositoryNames:
        organization_id = path_uuid("organization_id", organization_id)
        return await self._call(
            list_repositories.asyncio_detailed, RepositoryNames, organization_id
        )

    async def request_review(
        self,
        organization_id: UUID,
        repository_id: UUID,
        pull_request_number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        validate_path_number("pull_request_number", pull_request_number)
        return await self._call(
            request_pull_review.asyncio_detailed,
            RunNowResponse,
            organization_id,
            repository_id,
            pull_request_number,
            body=body,
        )

    async def request_patch_review(
        self, organization_id: UUID, repository_id: UUID, *, body: PatchReviewRequest
    ) -> PatchReviewResponse:
        """Request a patch review.

        Supplying ``verify_finding_ids`` requires the Fixes private beta. Without access,
        the API returns 403 ``private_beta_required`` for that request.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **Fixes**.
        """
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return await self._call(
            request_patch_review.asyncio_detailed,
            PatchReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def upload_coverage_reports(
        self, organization_id: UUID, repository_id: UUID, *, body: CoverageUploadRequest
    ) -> CoverageUploadResponse:
        """Upload coverage reports.

        This requires the PR automation private beta on GitHub.com and GitHub Enterprise Server
        or Merge request automation on GitLab. Without access, the API returns 403
        ``private_beta_required``.

        An organization administrator can open the Proofline console and go to
        Settings → Workspace → General & Notifications → Private beta.
        If the list is collapsed, select **Show features in private beta**.
        Select **Request access** for **PR automation** on GitHub.com and GitHub Enterprise Server
        or **Merge request automation** on GitLab.
        """
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return await self._call(
            upload_coverage_reports.asyncio_detailed,
            CoverageUploadResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def request_file_review(
        self, organization_id: UUID, repository_id: UUID, *, body: FileReviewRequest
    ) -> FileReviewResponse:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return await self._call(
            request_file_review.asyncio_detailed,
            FileReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return await self._call(
            stop_review.asyncio_detailed, StopResponse, organization_id, review_id
        )

    async def request_commit_review(
        self, organization_id: UUID, repository_id: UUID, *, body: CommitReviewRequest
    ) -> CommitReviewResponse:
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return await self._call(
            request_commit_review.asyncio_detailed,
            CommitReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return await self._call(
            rerun_review.asyncio_detailed, RerunResponse, organization_id, review_id
        )

    async def iter_reviews(
        self,
        organization_id: UUID,
        *,
        page_size: int = 100,
        max_pages: int = 100,
        max_items: int = 10_000,
        filters: ReviewFilters | None = None,
    ) -> AsyncIterator[ReviewSummary]:
        organization_id = path_uuid("organization_id", organization_id)
        params = _review_filters(filters)
        _page_limits(page_size, max_pages, max_items)
        params["limit"] = page_size
        seen: set[str] = set()
        cursor = params.get("cursor")
        if cursor:
            seen.add(cursor)
        count = 0
        for _ in range(max_pages):
            page = await self.list_reviews(organization_id, **params)
            for item in page.items:
                if count == max_items:
                    raise _review_item_limit(max_items)
                yield item
                count += 1
            cursor = _next_cursor(page, seen)
            if cursor is None:
                return
            params["cursor"] = cursor
        raise _review_page_limit(max_pages)

    async def wait_for_review(
        self,
        organization_id: UUID | str,
        review_id: UUID | str,
        *,
        timeout: float = 300,
        head_commit_sha: str | None = None,
    ) -> ReviewOutcome:
        if not _finite_seconds(timeout) or timeout < 0:
            raise ValueError("The review timeout must be a finite nonnegative number of seconds.")
        _head_commit(head_commit_sha)
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        url = _review_url(self._base_url, organization_id, review_id)
        last: CustomerReviewDetail | None = None
        interval = 5.0
        lost = 0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = await self.get_review(organization_id, review_id)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if timeout > 0 and error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    if not _read_again(error, timeout, lost):
                        raise
                    lost += 1
                    hold = _retry_after(error)
                else:
                    lost = 0
                    hold = 0.0
                    result = outcome(
                        last, url, review_id=review_id, head_commit_sha=head_commit_sha
                    )
                    if result is not None:
                        return result
                budget = _transport.remaining()
                # A Retry-After that reaches the deadline ends the wait without sleeping.
                if timeout == 0 or not budget or hold >= budget:
                    break
                await async_sleep(min(max(interval, hold), budget))
                interval = min(60, interval * 2)
            timed_out = outcome(
                last, url, "TIMED_OUT", review_id=review_id, head_commit_sha=head_commit_sha
            )
            return timed_out or ReviewOutcome("TIMED_OUT", url)

    async def wait_for_recheck(
        self,
        organization_id: UUID | str,
        subject: Literal["evidence", "finding", "fix"],
        subject_id: UUID | str,
        *,
        timeout: float = 300,
        commit_sha: str | None = None,
    ) -> RecheckOutcome:
        """Wait for a finding, fix, or evidence re-check to settle or return timed_out."""

        if not _finite_seconds(timeout) or timeout < 0:
            raise ValueError("The re-check timeout must be a finite nonnegative number of seconds.")
        if subject not in _RECHECK_SUBJECTS:
            raise ValueError("The re-check subject must be 'evidence', 'finding', or 'fix'.")
        _head_commit(commit_sha)
        organization_id = path_uuid("organization_id", organization_id)
        subject_id = path_uuid("subject_id", subject_id)
        last: RecheckResult | None = None
        interval = 5.0
        lost = 0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    page = await self.list_rechecks(organization_id, id=subject_id, subject=subject)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if (
                        timeout > 0
                        and error.type == "urn:proofline:sdk:timeout"
                        and (_transport.remaining() or 0) <= 0.001
                    ):
                        break
                    if not _read_again(error, timeout, lost):
                        raise
                    lost += 1
                    hold = _retry_after(error)
                else:
                    lost = 0
                    hold = 0.0
                    match = _select_recheck(page.rechecks, subject, subject_id, commit_sha)
                    if match is not None:
                        last = match
                        status = _TERMINAL_RECHECK_OUTCOMES.get(match.outcome)
                        if status is not None:
                            return RecheckOutcome(status, match, text(match.reason))
                budget = _transport.remaining()
                # A Retry-After that reaches the deadline ends the wait without sleeping.
                if timeout == 0 or not budget or hold >= budget:
                    break
                await async_sleep(min(max(interval, hold), budget))
                interval = min(60, interval * 2)
            if last is None:
                return RecheckOutcome("timed_out", None, "No matching re-check was recorded.")
            return RecheckOutcome("timed_out", last, text(last.reason))

    async def update_notification_default(
        self,
        organization_id: UUID,
        kind: NotificationKind,
        enabled: bool | None,
        *,
        max_conflicts: int = 3,
        max_retries: int = 2,
    ) -> NotificationDefaultUpdate:
        """Converge one organization inbox notification default on ``enabled``.

        Behaves asynchronously as ``ProoflineClient.update_notification_default``.
        """

        canonical_kind, desired, patch, conflict_limit, retry_limit = (
            notifications.validate_request(
                organization_id, kind, enabled, max_conflicts, max_retries
            )
        )
        conflicts = 0
        while True:
            current = await self.get_notification_defaults(organization_id)
            unchanged, if_match = notifications.converged_result(
                current, canonical_kind, desired, conflicts
            )
            if unchanged is not None:
                return unchanged
            key = str(uuid4())
            retry = 0
            while True:
                try:
                    updated = await self.patch_notification_defaults(
                        organization_id,
                        body=patch,
                        if_match=if_match,
                        idempotency_key=key,
                    )
                except _transport.RetryDeadlineExceeded:
                    raise
                except ProoflineError as error:
                    if notifications.undecided(error) and retry < retry_limit:
                        await async_sleep(notifications.retry_delay(retry))
                        retry += 1
                        continue
                    if notifications.revision_mismatch(error) and conflicts < conflict_limit:
                        conflicts += 1
                        break
                    raise
                return notifications.written_result(updated, canonical_kind, desired, conflicts)
