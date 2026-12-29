"""Filter, prompt and routing types shared by both clients."""

from __future__ import annotations

from typing import TypedDict, TypeVar
from uuid import UUID

from .._generated.models.agent_session_prompt_type_0 import AgentSessionPromptType0
from .._generated.models.agent_session_prompt_type_1 import AgentSessionPromptType1
from .._generated.models.finding_fix_prompt_type_0 import FindingFixPromptType0
from .._generated.models.finding_fix_prompt_type_1 import FindingFixPromptType1
from .._generated.models.review_routing_view_type_0 import ReviewRoutingViewType0
from .._generated.models.review_routing_view_type_1 import ReviewRoutingViewType1
from .._generated.models.review_routing_view_type_2 import ReviewRoutingViewType2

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
