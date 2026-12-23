"""Small sync and async facades over the generated review operations."""

from __future__ import annotations

import math
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator
from datetime import timedelta
from string import hexdigits
from time import sleep
from types import TracebackType
from typing import Any, Self, TypedDict, TypeVar, Unpack, cast, get_args
from urllib.parse import quote
from uuid import UUID, uuid4

import httpx2
from anyio import sleep as async_sleep
from pydantic import SecretStr

from . import _transport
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
    request_review,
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
from ._generated.models.verification_provider import VerificationProvider
from ._generated.models.verify_connection_request import VerifyConnectionRequest
from ._generated.types import UNSET, Response, Unset
from ._mcp import AsyncMcpClient, McpClient
from ._transport import ProoflineError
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
from .fixes import AsyncFixesClient, FixesClient, _uuid
from .knowledge import AsyncKnowledgeClient, KnowledgeClient
from .outcomes import (
    ConnectionVerification,
    ReviewOutcome,
    approval_pending,
    outcome,
    verified,
)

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


def _as_uuid(field: str, value: UUID | str) -> UUID:
    return value if isinstance(value, UUID) else _uuid(field, value)


def _verification_provider(value: VerificationProvider | str) -> VerificationProvider:
    if isinstance(value, VerificationProvider):
        return value
    if isinstance(value, str) and value in ("AWS", "GCP", "AZURE"):
        return VerificationProvider(value)
    raise ValueError("provider must be AWS, GCP or AZURE.")


def _review_url(base_url: str, organization_id: UUID, review_id: UUID) -> str:
    return (
        f"{base_url}/orgs/by-id/{quote(str(organization_id), safe='')}"
        f"/reviews/{quote(str(review_id), safe='')}"
    )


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


def _review_number(field: str, value: object, maximum: int = (1 << 63) - 1) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or not 1 <= value <= maximum:
        raise ValueError(f"{field} must be an integer between 1 and {maximum}.")


def _review_filters(filters: ReviewFilters | None) -> None:
    if filters is None:
        return
    cursor = filters.get("cursor")
    if cursor is not None and (
        not isinstance(cursor, str)
        or not cursor
        or any(c.isspace() or _ascii_control(c) for c in cursor)
    ):
        raise ValueError("cursor must be a nonempty string without whitespace or ASCII controls.")
    limit = filters.get("limit")
    if limit is not None:
        _review_number("limit", limit, maximum=100)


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
    seen.add(cursor)
    return cursor


class ProoflineClient(Operations):
    """Synchronous typed HTTP operations.

    Name resolution, connection, TLS and socket operations stop at the configured
    HTTP timeout and at a wait deadline.
    """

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
        organization_id = _as_uuid("organization_id", organization_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_filters(filters)
        return self._call(list_reviews.sync_detailed, ReviewPage, organization_id, **filters)

    def list_pull_request_reviews(
        self,
        organization_id: UUID,
        repository: str,
        pull_request_number: int,
        *,
        filters: ReviewFilters | None = None,
    ) -> ReviewPage:
        organization_id = _as_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        _review_number("pull_request_number", pull_request_number)
        _review_filters(filters)
        params = dict(filters or {})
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        _review_number("pull_request_number", pull_request_number)
        _review_number("run_number", run_number)
        return self._call(
            get_pull_request_review.sync_detailed,
            CustomerReviewDetail,
            organization_id,
            repository,
            pull_request_number,
            run_number,
        )

    def get_deployment_review(self, organization_id: UUID, public_key: str) -> CustomerReviewDetail:
        organization_id = _as_uuid("organization_id", organization_id)
        _review_coordinate("public_key", public_key)
        return self._call(
            get_deployment_review.sync_detailed, CustomerReviewDetail, organization_id, public_key
        )

    def get_review(self, organization_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        return self._call(
            get_review.sync_detailed, CustomerReviewDetail, organization_id, review_id
        )

    def get_review_routing(self, organization_id: UUID, review_id: UUID) -> ReviewRoutingView:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        return self._call(
            get_review_routing.sync_detailed,
            _REVIEW_ROUTING_MODELS,
            organization_id,
            review_id,
        )

    def get_assessment(
        self, organization_id: UUID, review_id: UUID, assessment_id: UUID
    ) -> CustomerAssessmentDetail:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        assessment_id = _as_uuid("assessment_id", assessment_id)
        return self._call(
            get_assessment.sync_detailed,
            CustomerAssessmentDetail,
            organization_id,
            review_id,
            assessment_id,
        )

    def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
        return self._call(get_finding.sync_detailed, CustomerFinding, organization_id, finding_id)

    def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        organization_id = _as_uuid("organization_id", organization_id)
        session_id = _as_uuid("session_id", session_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
        return self._call(
            get_finding_fix_prompt.sync_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    def get_review_guidance(self, organization_id: UUID, repository_id: UUID) -> RepositoryGuidance:
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        return self._call(
            get_review_guidance.sync_detailed, RepositoryGuidance, organization_id, repository_id
        )

    def list_repositories(self, organization_id: UUID) -> RepositoryNames:
        organization_id = _as_uuid("organization_id", organization_id)
        return self._call(list_repositories.sync_detailed, RepositoryNames, organization_id)

    def request_review(
        self,
        organization_id: UUID,
        repository_id: UUID,
        pull_request_number: int,
        *,
        body: RunNowRequest | Unset = UNSET,
    ) -> RunNowResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        _review_number("pull_request_number", pull_request_number)
        return self._call(
            request_review.sync_detailed,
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        return self._call(
            request_file_review.sync_detailed,
            FileReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        return self._call(stop_review.sync_detailed, StopResponse, organization_id, review_id)

    def request_commit_review(
        self, organization_id: UUID, repository_id: UUID, *, body: CommitReviewRequest
    ) -> CommitReviewResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        return self._call(
            request_commit_review.sync_detailed,
            CommitReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_filters(filters)
        _page_limits(page_size, max_pages, max_items)
        params: ReviewFilters = {}
        if filters:
            params.update(filters)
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
        """

        if not _finite_seconds(timeout) or timeout < 0:
            raise ValueError("The review timeout must be a finite nonnegative number of seconds.")
        _head_commit(head_commit_sha)
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        url = _review_url(self._base_url, organization_id, review_id)
        last: CustomerReviewDetail | None = None
        interval = 5.0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = self.get_review(organization_id, review_id)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if timeout > 0 and error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    raise
                result = outcome(last, url, review_id=review_id, head_commit_sha=head_commit_sha)
                if result is not None:
                    return result
                budget = _transport.remaining()
                if timeout == 0 or not budget:
                    break
                sleep(min(interval, budget))
                interval = min(60, interval * 2)
            timed_out = outcome(
                last, url, "TIMED_OUT", review_id=review_id, head_commit_sha=head_commit_sha
            )
            return timed_out or ReviewOutcome("TIMED_OUT", url)

    def request_connection_verification(
        self,
        organization_id: UUID | str,
        provider: VerificationProvider | str,
        connection_id: UUID | str,
        *,
        idempotency_key: UUID | str | None = None,
    ) -> ConnectionVerification:
        """Request verification of a cloud connection and report where it stands.

        A request the server records as an approval proposal returns
        APPROVAL_REQUIRED with approval_url, the browser link where an
        administrator reviews it. This method sends one request and does not
        poll or wait.

        The server's answer after browser approval is WATCHING for AWS: a receipt
        for a watch whose verdict arrives later, not a verdict. For GCP and AZURE
        it is VERDICT with state in the server's own word.

        A call without idempotency_key sends a new key, which cannot recover an
        earlier proposal. Pass the returned idempotency_key back, with the same
        provider and connection, to ask about the same proposal.

        Known limit: the public contract does not say what a repeat with the same
        key returns after approval, and this helper was not tested against a live
        server. It reports whatever the server answers and promises no verdict on
        a repeat.
        """

        organization_id = _as_uuid("organization_id", organization_id)
        provider = _verification_provider(provider)
        connection_id = _as_uuid("connection_id", connection_id)
        key = uuid4() if idempotency_key is None else _as_uuid("idempotency_key", idempotency_key)
        try:
            result = self.verify_connection(
                organization_id,
                body=VerifyConnectionRequest(connection_id=connection_id, provider=provider),
                idempotency_key=key,
            )
        except ProoflineError as error:
            pending = approval_pending(error, key, provider, connection_id)
            if pending is None:
                raise
            return pending
        return verified(result, key, provider, connection_id)


class AsyncProoflineClient(AsyncOperations):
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
        organization_id = _as_uuid("organization_id", organization_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_filters(filters)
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        _review_number("pull_request_number", pull_request_number)
        _review_filters(filters)
        params = dict(filters or {})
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_coordinate("repository", repository)
        _review_number("pull_request_number", pull_request_number)
        _review_number("run_number", run_number)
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_coordinate("public_key", public_key)
        return await self._call(
            get_deployment_review.asyncio_detailed,
            CustomerReviewDetail,
            organization_id,
            public_key,
        )

    async def get_review(self, organization_id: UUID, review_id: UUID) -> CustomerReviewDetail:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        return await self._call(
            get_review.asyncio_detailed, CustomerReviewDetail, organization_id, review_id
        )

    async def get_review_routing(self, organization_id: UUID, review_id: UUID) -> ReviewRoutingView:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        return await self._call(
            get_review_routing.asyncio_detailed,
            _REVIEW_ROUTING_MODELS,
            organization_id,
            review_id,
        )

    async def get_assessment(
        self, organization_id: UUID, review_id: UUID, assessment_id: UUID
    ) -> CustomerAssessmentDetail:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        assessment_id = _as_uuid("assessment_id", assessment_id)
        return await self._call(
            get_assessment.asyncio_detailed,
            CustomerAssessmentDetail,
            organization_id,
            review_id,
            assessment_id,
        )

    async def get_finding(self, organization_id: UUID, finding_id: UUID) -> CustomerFinding:
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
        return await self._call(
            get_finding.asyncio_detailed, CustomerFinding, organization_id, finding_id
        )

    async def get_agent_session(self, organization_id: UUID, session_id: UUID) -> AgentSession:
        organization_id = _as_uuid("organization_id", organization_id)
        session_id = _as_uuid("session_id", session_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        finding_id = _as_uuid("finding_id", finding_id)
        return await self._call(
            get_finding_fix_prompt.asyncio_detailed,
            _FINDING_FIX_PROMPT_MODELS,
            organization_id,
            finding_id,
        )

    async def get_review_guidance(
        self, organization_id: UUID, repository_id: UUID
    ) -> RepositoryGuidance:
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        return await self._call(
            get_review_guidance.asyncio_detailed, RepositoryGuidance, organization_id, repository_id
        )

    async def list_repositories(self, organization_id: UUID) -> RepositoryNames:
        organization_id = _as_uuid("organization_id", organization_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        _review_number("pull_request_number", pull_request_number)
        return await self._call(
            request_review.asyncio_detailed,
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        return await self._call(
            request_file_review.asyncio_detailed,
            FileReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        return await self._call(
            stop_review.asyncio_detailed, StopResponse, organization_id, review_id
        )

    async def request_commit_review(
        self, organization_id: UUID, repository_id: UUID, *, body: CommitReviewRequest
    ) -> CommitReviewResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        repository_id = _as_uuid("repository_id", repository_id)
        return await self._call(
            request_commit_review.asyncio_detailed,
            CommitReviewResponse,
            organization_id,
            repository_id,
            body=body,
        )

    async def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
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
        organization_id = _as_uuid("organization_id", organization_id)
        _review_filters(filters)
        _page_limits(page_size, max_pages, max_items)
        params: ReviewFilters = {}
        if filters:
            params.update(filters)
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
        organization_id = _as_uuid("organization_id", organization_id)
        review_id = _as_uuid("review_id", review_id)
        url = _review_url(self._base_url, organization_id, review_id)
        last: CustomerReviewDetail | None = None
        interval = 5.0
        with _transport.review_wait_budget(timeout):
            while timeout == 0 or (_transport.remaining() or 0) > 0:
                try:
                    last = await self.get_review(organization_id, review_id)
                except _transport.RetryDeadlineExceeded:
                    break
                except ProoflineError as error:
                    if timeout > 0 and error.status == 0 and (_transport.remaining() or 0) <= 0:
                        break
                    raise
                result = outcome(last, url, review_id=review_id, head_commit_sha=head_commit_sha)
                if result is not None:
                    return result
                budget = _transport.remaining()
                if timeout == 0 or not budget:
                    break
                await async_sleep(min(interval, budget))
                interval = min(60, interval * 2)
            timed_out = outcome(
                last, url, "TIMED_OUT", review_id=review_id, head_commit_sha=head_commit_sha
            )
            return timed_out or ReviewOutcome("TIMED_OUT", url)

    async def request_connection_verification(
        self,
        organization_id: UUID | str,
        provider: VerificationProvider | str,
        connection_id: UUID | str,
        *,
        idempotency_key: UUID | str | None = None,
    ) -> ConnectionVerification:
        """Request verification of a cloud connection and report where it stands.

        A request the server records as an approval proposal returns
        APPROVAL_REQUIRED with approval_url, the browser link where an
        administrator reviews it. This method sends one request and does not
        poll or wait.

        The server's answer after browser approval is WATCHING for AWS: a receipt
        for a watch whose verdict arrives later, not a verdict. For GCP and AZURE
        it is VERDICT with state in the server's own word.

        A call without idempotency_key sends a new key, which cannot recover an
        earlier proposal. Pass the returned idempotency_key back, with the same
        provider and connection, to ask about the same proposal.

        Known limit: the public contract does not say what a repeat with the same
        key returns after approval, and this helper was not tested against a live
        server. It reports whatever the server answers and promises no verdict on
        a repeat.
        """

        organization_id = _as_uuid("organization_id", organization_id)
        provider = _verification_provider(provider)
        connection_id = _as_uuid("connection_id", connection_id)
        key = uuid4() if idempotency_key is None else _as_uuid("idempotency_key", idempotency_key)
        try:
            result = await self.verify_connection(
                organization_id,
                body=VerifyConnectionRequest(connection_id=connection_id, provider=provider),
                idempotency_key=key,
            )
        except ProoflineError as error:
            pending = approval_pending(error, key, provider, connection_id)
            if pending is None:
                raise
            return pending
        return verified(result, key, provider, connection_id)
