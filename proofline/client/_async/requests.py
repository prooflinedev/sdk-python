"""Review requests, reruns, stops and coverage uploads for the asynchronous client."""

from __future__ import annotations

from uuid import UUID

from ..._generated.api.default import (
    request_commit_review,
    request_file_review,
    request_patch_review,
    request_review,
    rerun_review,
    stop_review,
    upload_coverage_reports,
)
from ..._generated.models.commit_review_request import CommitReviewRequest
from ..._generated.models.commit_review_response import CommitReviewResponse
from ..._generated.models.coverage_upload_request import CoverageUploadRequest
from ..._generated.models.coverage_upload_response import CoverageUploadResponse
from ..._generated.models.file_review_request import FileReviewRequest
from ..._generated.models.file_review_response import FileReviewResponse
from ..._generated.models.patch_review_request import PatchReviewRequest
from ..._generated.models.patch_review_response import PatchReviewResponse
from ..._generated.models.rerun_response import RerunResponse
from ..._generated.models.run_now_request import RunNowRequest
from ..._generated.models.run_now_response import RunNowResponse
from ..._generated.models.stop_response import StopResponse
from ..._generated.types import UNSET, Unset
from ..._transport import path_uuid, validate_path_number
from .base import BaseClient


class RequestMethods(BaseClient):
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
        organization_id = path_uuid("organization_id", organization_id)
        repository_id = path_uuid("repository_id", repository_id)
        return await self._call(
            request_patch_review.asyncio_detailed,
            PatchReviewResponse,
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

    async def stop_review(self, organization_id: UUID, review_id: UUID) -> StopResponse:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return await self._call(
            stop_review.asyncio_detailed, StopResponse, organization_id, review_id
        )

    async def rerun_review(self, organization_id: UUID, review_id: UUID) -> RerunResponse:
        organization_id = path_uuid("organization_id", organization_id)
        review_id = path_uuid("review_id", review_id)
        return await self._call(
            rerun_review.asyncio_detailed, RerunResponse, organization_id, review_id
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
