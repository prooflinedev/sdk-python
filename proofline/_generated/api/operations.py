"""Typed methods generated from the public operations without custom adapters."""

from typing import cast
from uuid import UUID

from ... import _transport
from ..client import AuthenticatedClient
from ..models.commit_deploy_verifications import CommitDeployVerifications
from ..models.repository_address import RepositoryAddress
from ..models.scan_request_body import ScanRequestBody
from ..models.scan_response import ScanResponse
from ..models.source_provider import SourceProvider
from ..types import UNSET, Unset
from .default import get_commit_deploy_verifications as operation_get_commit_deploy_verifications
from .default import request_scan as operation_request_scan
from .default import resolve_source_repository as operation_resolve_source_repository


class Operations:
    _api: AuthenticatedClient

    def get_commit_deploy_verifications(
        self,
        org_id: UUID,
        repo_id: UUID,
        commit_sha: str,
    ) -> CommitDeployVerifications:
        with _transport.operation_errors():
            response = operation_get_commit_deploy_verifications.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                commit_sha=commit_sha,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CommitDeployVerifications, response.parsed)

    def request_scan(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ScanRequestBody,
    ) -> ScanResponse:
        with _transport.operation_errors():
            response = operation_request_scan.sync_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanResponse, response.parsed)

    def resolve_source_repository(
        self,
        org_id: UUID,
        *,
        full_name: None | str | Unset = UNSET,
        host: None | str | Unset = UNSET,
        object_id: None | str | Unset = UNSET,
        provider: None | SourceProvider | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
    ) -> RepositoryAddress:
        with _transport.operation_errors():
            response = operation_resolve_source_repository.sync_detailed(
                client=self._api,
                org_id=org_id,
                full_name=full_name,
                host=host,
                object_id=object_id,
                provider=provider,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryAddress, response.parsed)


class AsyncOperations:
    _api: AuthenticatedClient

    async def get_commit_deploy_verifications(
        self,
        org_id: UUID,
        repo_id: UUID,
        commit_sha: str,
    ) -> CommitDeployVerifications:
        with _transport.operation_errors():
            response = await operation_get_commit_deploy_verifications.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                commit_sha=commit_sha,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(CommitDeployVerifications, response.parsed)

    async def request_scan(
        self,
        org_id: UUID,
        repo_id: UUID,
        *,
        body: ScanRequestBody,
    ) -> ScanResponse:
        with _transport.operation_errors():
            response = await operation_request_scan.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                repo_id=repo_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ScanResponse, response.parsed)

    async def resolve_source_repository(
        self,
        org_id: UUID,
        *,
        full_name: None | str | Unset = UNSET,
        host: None | str | Unset = UNSET,
        object_id: None | str | Unset = UNSET,
        provider: None | SourceProvider | Unset = UNSET,
        repository_id: None | Unset | UUID = UNSET,
    ) -> RepositoryAddress:
        with _transport.operation_errors():
            response = await operation_resolve_source_repository.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                full_name=full_name,
                host=host,
                object_id=object_id,
                provider=provider,
                repository_id=repository_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(RepositoryAddress, response.parsed)
