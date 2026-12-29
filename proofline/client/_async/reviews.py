"""Review and repository reads for the asynchronous client."""

from __future__ import annotations

from collections.abc import AsyncIterator
from typing import Unpack
from uuid import UUID

from ..._generated.api.default import (
    get_assessment,
    get_deployment_review,
    get_pull_request_review,
    get_review,
    get_review_guidance,
    get_review_routing,
    list_pull_request_reviews,
    list_repositories,
    list_reviews,
)
from ..._generated.models.customer_assessment_detail import CustomerAssessmentDetail
from ..._generated.models.customer_review_detail import CustomerReviewDetail
from ..._generated.models.repository_guidance import RepositoryGuidance
from ..._generated.models.repository_names import RepositoryNames
from ..._generated.models.review_page import ReviewPage
from ..._generated.models.review_summary import ReviewSummary
from ..._transport import path_uuid, validate_path_number
from .._pagination import _next_cursor, _review_item_limit, _review_page_limit
from .._types import _REVIEW_ROUTING_MODELS, ReviewFilters, ReviewRoutingView
from .._validation import _page_limits, _review_coordinate, _review_filters
from .base import BaseClient


class ReviewMethods(BaseClient):
    async def list_reviews(
        self, organization_id: UUID, **filters: Unpack[ReviewFilters]
    ) -> ReviewPage:
        organization_id = path_uuid("organization_id", organization_id)
        filters = _review_filters(filters)
        return await self._call(
            list_reviews.asyncio_detailed, ReviewPage, organization_id, **filters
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

    async def list_pull_request_reviews(
        self,
        organization_id: UUID,
        repository: str,
        pull_request_number: int,
        *,
        filters: ReviewFilters | None = None,
    ) -> ReviewPage:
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
