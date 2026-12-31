"""Published knowledge operations through the scoped MCP server."""

import re
import warnings
from uuid import UUID

from pydantic import BaseModel, Field, ValidationError

from ._frames import guard_public_methods
from ._mcp import AsyncMcpTools, KnowledgeResult, McpTools, _refused, _repository
from ._transport import parse_uuid_text, path_uuid


class WalkthroughReference(BaseModel):
    untrusted_text: str
    url: str


class WalkthroughText(BaseModel):
    untrusted_text: str
    references: list[WalkthroughReference] = Field(default_factory=list)


class WalkthroughCitation(BaseModel):
    repository_id: str
    commit_sha: str
    side: str
    path: WalkthroughText
    start_line: int = Field(ge=0)
    end_line: int = Field(ge=0)


class WalkthroughSentence(BaseModel):
    text: WalkthroughText
    citation: WalkthroughCitation


class WalkthroughPart(BaseModel):
    number: int = Field(ge=0)
    title: WalkthroughText | None = None
    description: WalkthroughText | None = None
    explanation: list[WalkthroughSentence]


class WalkthroughFinding(BaseModel):
    id: str
    claim: WalkthroughText


class WalkthroughScorecard(BaseModel):
    text: WalkthroughText
    findings: list[WalkthroughFinding]


class Walkthrough(BaseModel):
    purpose: WalkthroughText | None = None
    purpose_quote: WalkthroughText | None = None
    parts: list[WalkthroughPart]
    truncated: bool
    scorecard_explanation: WalkthroughScorecard | None = None


class WalkthroughResult(BaseModel):
    """A stored walkthrough or an authorized review with none available."""

    review_id: str
    repository_id: str
    provider: str
    provider_host: str | None = None
    """The host the repository is recorded on, such as ``github.com``, a GitHub
    Enterprise Server host or a GitLab host. ``None`` when the server omits it."""
    repository_name: WalkthroughText | None = None
    change_title: WalkthroughText | None = None
    head_commit_sha: str | None = None
    walkthrough_url: str | None = None
    walkthrough: Walkthrough | None
    """``None`` when the review has no stored walkthrough. To request one, open
    ``walkthrough_url`` and choose **Write a walkthrough**. Your organization needs
    access to the **PR automation** private beta on GitHub.com and GitHub Enterprise
    Server or the **Merge request automation** private beta on GitLab.

    To request access, an administrator of the organization opens
    **Settings → Workspace → General & Notifications → Private beta** in the Proofline
    console, selects **Show features in private beta** if the list is collapsed and
    chooses **Request access** for that feature."""

    @property
    def message(self) -> str | None:
        if self.walkthrough is None:
            # The console names the change automation beta in the provider's terms.
            beta = {"github": "PR automation", "gitlab": "Merge request automation"}.get(
                self.provider
            )
            label = f" ({beta})" if beta else ""
            request = beta or (
                "PR automation on GitHub.com and GitHub Enterprise Server "
                "or Merge request automation on GitLab"
            )
            return (
                "This review has no stored walkthrough. Writing a walkthrough is in "
                f"private beta{label}. In an admitted organization, open the "
                "latest review’s Walkthrough tab in the console and choose Write a "
                "walkthrough. To request access, an administrator of the organization "
                "opens Settings → Workspace → General & Notifications → Private beta "
                "in the Proofline console, selects Show features in private beta and "
                f"chooses Request access for {request}."
            )
        return None


def _walkthrough(result: KnowledgeResult) -> WalkthroughResult:
    payload = result.get("structuredContent", {})
    if result.get("isError") or payload.get("ok") is False:
        error = payload.get("error")
        if not isinstance(error, dict):
            raise _refused()
        code = error.get("code")
        message = error.get("message")
        if not isinstance(code, str):
            code = None
        if isinstance(message, str):
            raise _refused(message, code=code)
        raise _refused(code=code)
    if payload.get("ok") is not True:
        raise _refused()
    try:
        return WalkthroughResult.model_validate(payload.get("data"), strict=True)
    except ValidationError:
        raise _refused() from None


def _walkthrough_for_review(result: KnowledgeResult, expected: UUID) -> WalkthroughResult:
    read = _walkthrough(result)
    try:
        returned = parse_uuid_text("review_id", read.review_id)
    except ValueError:
        raise _refused() from None
    if returned != expected:
        raise _refused()
    return read


def _ask_codebase_args(repository: str, question: str, commit: str | None) -> dict[str, str]:
    # Only ASCII paths qualify, so their character and UTF-8 byte counts agree.
    if (
        not isinstance(repository, str)
        or len(repository) > 1024
        or not re.fullmatch(r"(?:[A-Za-z0-9._-]+/)+[A-Za-z0-9._-]+", repository)
        or any(part in (".", "..") for part in repository.split("/"))
    ):
        raise ValueError(
            "repository must be a full path such as owner/repo or group/subgroup/project "
            "of at most 1024 bytes, with no . or .. segments."
        )
    if (
        not isinstance(question, str)
        or not 1 <= len(question.strip()) <= 4000
        or any(0xD800 <= ord(ch) <= 0xDFFF for ch in question)
    ):
        raise ValueError(
            "question must contain 1 to 4000 Unicode scalar values after trimming whitespace."
        )
    if commit is not None and (
        not isinstance(commit, str) or not re.fullmatch(r"[0-9a-fA-F]{40}", commit)
    ):
        raise ValueError("commit must be a full 40-character hexadecimal SHA.")
    return {**_repository(repository, commit), "question": question}


def _uuid_text(field: str, value: str | UUID) -> str:
    if isinstance(value, UUID):
        return str(value)
    parse_uuid_text(field, value)
    return value


def _parked(method: str) -> str:
    if method in {"list_wiki_pages", "get_wiki_page"}:
        availability = "only GitLab members can read published wiki pages"
    elif method in {"get_plan", "get_plan_implementation"}:
        availability = "only GitLab members can read retained plans and implementations"
    else:
        availability = "the hosted Proofline server refuses it"
    return (
        f"{method} is deprecated: {availability}. "
        "Use ask_codebase or get_architecture_document instead."
    )


@guard_public_methods
class KnowledgeClient(McpTools):
    def list_wiki_pages(
        self, repository: str, *, commit: str | None = None, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read published wiki pages.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("list_wiki_pages"), DeprecationWarning, stacklevel=3)
        return self._call(
            "list_wiki_pages", _repository(repository, commit), organization_id=organization_id
        )

    def get_wiki_page(
        self,
        repository: str,
        page_key: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read published wiki pages.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("get_wiki_page"), DeprecationWarning, stacklevel=3)
        return self._call(
            "get_wiki_page",
            {**_repository(repository, commit), "page_key": page_key},
            organization_id=organization_id,
        )

    def ask_codebase(
        self,
        repository: str,
        question: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        return self._call(
            "ask_codebase",
            _ask_codebase_args(repository, question, commit),
            organization_id=organization_id,
        )

    def get_walkthrough(
        self, review_id: str | UUID, *, organization_id: str | None = None
    ) -> WalkthroughResult:
        """Read a stored walkthrough without requesting one. Refusals raise ProoflineError.

        Reading a stored walkthrough does not require a private beta. Generating one
        requires the **PR automation** private beta on GitHub.com and GitHub Enterprise
        Server or the **Merge request automation** private beta on GitLab.

        To request access, an administrator of the organization opens
        **Settings → Workspace → General & Notifications → Private beta** in the Proofline
        console, selects **Show features in private beta** if the list is collapsed and
        chooses **Request access** for that feature.
        """
        expected = path_uuid("review_id", review_id)
        result = self._call(
            "get_walkthrough",
            {"review_id": str(review_id)},
            organization_id=organization_id,
        )
        return _walkthrough_for_review(result, expected)

    def get_architecture_document(
        self, environment_id: str | UUID, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return self._call(
            "get_architecture_document",
            {"environment_id": _uuid_text("environment_id", environment_id)},
            organization_id=organization_id,
        )

    def get_plan(self, plan_id: str, *, organization_id: str | None = None) -> KnowledgeResult:
        """Deprecated: only GitLab members can read retained plans and implementations.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("get_plan"), DeprecationWarning, stacklevel=3)
        return self._call("get_plan", {"plan_id": plan_id}, organization_id=organization_id)

    def start_plan_implementation(
        self, plan_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: the hosted Proofline server refuses this call.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("start_plan_implementation"), DeprecationWarning, stacklevel=3)
        return self._call(
            "start_plan_implementation", {"plan_id": plan_id}, organization_id=organization_id
        )

    def get_plan_implementation(
        self, implementation_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read retained plans and implementations.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("get_plan_implementation"), DeprecationWarning, stacklevel=3)
        return self._call(
            "get_plan_implementation",
            {"implementation_id": implementation_id},
            organization_id=organization_id,
        )


@guard_public_methods
class AsyncKnowledgeClient(AsyncMcpTools):
    async def list_wiki_pages(
        self, repository: str, *, commit: str | None = None, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read published wiki pages.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("list_wiki_pages"), DeprecationWarning, stacklevel=3)
        return await self._call(
            "list_wiki_pages", _repository(repository, commit), organization_id=organization_id
        )

    async def get_wiki_page(
        self,
        repository: str,
        page_key: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read published wiki pages.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("get_wiki_page"), DeprecationWarning, stacklevel=3)
        return await self._call(
            "get_wiki_page",
            {**_repository(repository, commit), "page_key": page_key},
            organization_id=organization_id,
        )

    async def ask_codebase(
        self,
        repository: str,
        question: str,
        *,
        commit: str | None = None,
        organization_id: str | None = None,
    ) -> KnowledgeResult:
        return await self._call(
            "ask_codebase",
            _ask_codebase_args(repository, question, commit),
            organization_id=organization_id,
        )

    async def get_walkthrough(
        self, review_id: str | UUID, *, organization_id: str | None = None
    ) -> WalkthroughResult:
        """Read a stored walkthrough without requesting one. Refusals raise ProoflineError.

        Reading a stored walkthrough does not require a private beta. Generating one
        requires the **PR automation** private beta on GitHub.com and GitHub Enterprise
        Server or the **Merge request automation** private beta on GitLab.

        To request access, an administrator of the organization opens
        **Settings → Workspace → General & Notifications → Private beta** in the Proofline
        console, selects **Show features in private beta** if the list is collapsed and
        chooses **Request access** for that feature.
        """
        expected = path_uuid("review_id", review_id)
        result = await self._call(
            "get_walkthrough",
            {"review_id": str(review_id)},
            organization_id=organization_id,
        )
        return _walkthrough_for_review(result, expected)

    async def get_architecture_document(
        self, environment_id: str | UUID, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        return await self._call(
            "get_architecture_document",
            {"environment_id": _uuid_text("environment_id", environment_id)},
            organization_id=organization_id,
        )

    async def get_plan(
        self, plan_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read retained plans and implementations.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("get_plan"), DeprecationWarning, stacklevel=3)
        return await self._call("get_plan", {"plan_id": plan_id}, organization_id=organization_id)

    async def start_plan_implementation(
        self, plan_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: the hosted Proofline server refuses this call.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("start_plan_implementation"), DeprecationWarning, stacklevel=3)
        return await self._call(
            "start_plan_implementation", {"plan_id": plan_id}, organization_id=organization_id
        )

    async def get_plan_implementation(
        self, implementation_id: str, *, organization_id: str | None = None
    ) -> KnowledgeResult:
        """Deprecated: only GitLab members can read retained plans and implementations.

        Use ask_codebase or get_architecture_document instead.
        """
        warnings.warn(_parked("get_plan_implementation"), DeprecationWarning, stacklevel=3)
        return await self._call(
            "get_plan_implementation",
            {"implementation_id": implementation_id},
            organization_id=organization_id,
        )
