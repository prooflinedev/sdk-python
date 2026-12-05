"""Typed methods generated from the public operations without custom adapters."""

from typing import cast
from uuid import UUID

from ... import _transport
from ..client import AuthenticatedClient
from ..models.commit_deploy_verifications import CommitDeployVerifications
from ..models.configuration_approval import ConfigurationApproval
from ..models.enterprise_configuration import EnterpriseConfiguration
from ..models.enterprise_configuration_plan import EnterpriseConfigurationPlan
from ..models.enterprise_configuration_plan_request import EnterpriseConfigurationPlanRequest
from ..models.enterprise_organization_page import EnterpriseOrganizationPage
from ..models.repository_address import RepositoryAddress
from ..models.scan_request_body import ScanRequestBody
from ..models.scan_response import ScanResponse
from ..models.secret_value import SecretValue
from ..models.source_provider import SourceProvider
from ..models.stored_secret import StoredSecret
from ..types import UNSET, Unset
from .default import get_commit_deploy_verifications as operation_get_commit_deploy_verifications
from .default import get_configuration_approval as operation_get_configuration_approval
from .default import list_enterprise_organizations as operation_list_enterprise_organizations
from .default import plan_enterprise_configuration as operation_plan_enterprise_configuration
from .default import put_organization_secret as operation_put_organization_secret
from .default import read_enterprise_config as operation_read_enterprise_config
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

    def get_configuration_approval(
        self,
        org_id: UUID,
        approval_id: UUID,
    ) -> ConfigurationApproval:
        with _transport.operation_errors():
            response = operation_get_configuration_approval.sync_detailed(
                client=self._api,
                org_id=org_id,
                approval_id=approval_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationApproval, response.parsed)

    def list_enterprise_organizations(
        self,
        enterprise_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> EnterpriseOrganizationPage:
        with _transport.operation_errors():
            response = operation_list_enterprise_organizations.sync_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseOrganizationPage, response.parsed)

    def plan_enterprise_configuration(
        self,
        enterprise_id: UUID,
        *,
        body: EnterpriseConfigurationPlanRequest,
    ) -> EnterpriseConfigurationPlan:
        with _transport.operation_errors():
            response = operation_plan_enterprise_configuration.sync_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseConfigurationPlan, response.parsed)

    def put_organization_secret(
        self,
        org_id: UUID,
        name: str,
        *,
        body: SecretValue,
    ) -> StoredSecret:
        with _transport.operation_errors():
            response = operation_put_organization_secret.sync_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(StoredSecret, response.parsed)

    def read_enterprise_config(
        self,
        enterprise: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[EnterpriseConfiguration]:
        with _transport.operation_errors():
            response = operation_read_enterprise_config.sync_detailed(
                client=self._api,
                enterprise=enterprise,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(EnterpriseConfiguration, response.parsed), response.headers.get("ETag")
            )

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

    async def get_configuration_approval(
        self,
        org_id: UUID,
        approval_id: UUID,
    ) -> ConfigurationApproval:
        with _transport.operation_errors():
            response = await operation_get_configuration_approval.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                approval_id=approval_id,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(ConfigurationApproval, response.parsed)

    async def list_enterprise_organizations(
        self,
        enterprise_id: UUID,
        *,
        cursor: None | str | Unset = UNSET,
        limit: int | None | Unset = UNSET,
    ) -> EnterpriseOrganizationPage:
        with _transport.operation_errors():
            response = await operation_list_enterprise_organizations.asyncio_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                cursor=cursor,
                limit=limit,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseOrganizationPage, response.parsed)

    async def plan_enterprise_configuration(
        self,
        enterprise_id: UUID,
        *,
        body: EnterpriseConfigurationPlanRequest,
    ) -> EnterpriseConfigurationPlan:
        with _transport.operation_errors():
            response = await operation_plan_enterprise_configuration.asyncio_detailed(
                client=self._api,
                enterprise_id=enterprise_id,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(EnterpriseConfigurationPlan, response.parsed)

    async def put_organization_secret(
        self,
        org_id: UUID,
        name: str,
        *,
        body: SecretValue,
    ) -> StoredSecret:
        with _transport.operation_errors():
            response = await operation_put_organization_secret.asyncio_detailed(
                client=self._api,
                org_id=org_id,
                name=name,
                body=body,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return cast(StoredSecret, response.parsed)

    async def read_enterprise_config(
        self,
        enterprise: UUID,
        *,
        explain: bool | Unset = False,
    ) -> _transport.RevisionResponse[EnterpriseConfiguration]:
        with _transport.operation_errors():
            response = await operation_read_enterprise_config.asyncio_detailed(
                client=self._api,
                enterprise=enterprise,
                explain=explain,
            )
            if not (response.status_code == 200):
                raise _transport.invalid_response()
            return _transport.RevisionResponse(
                cast(EnterpriseConfiguration, response.parsed), response.headers.get("ETag")
            )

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
