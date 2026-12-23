from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.commit_deploy_verifications import CommitDeployVerifications
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    commit_sha: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{org_id}/repositories/{repo_id}/commits/{commit_sha}/deploy-verifications".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
            commit_sha=quote(str(commit_sha), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CommitDeployVerifications | Problem:
    if response.status_code == 200:
        response_200 = CommitDeployVerifications.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CommitDeployVerifications | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    repo_id: UUID,
    commit_sha: str,
    *,
    client: AuthenticatedClient,
) -> Response[CommitDeployVerifications | Problem]:
    """Get Verify results for a commit

     Returns recorded deployments of one exact commit in the repository across the organization's
    environments. Each entry gives its Proofline environment ID, console page when available, and any
    recorded verification state, regression, check results, due times and evidence gaps. Select a GitLab
    deployment by `gitlab_deployment_id` within this project. `gitlab_environment` names its GitLab
    environment. A GitHub deploy is selected by `github_environment`, `deployment_task`,
    `github_deployment_ids`, `workflow_run_id` and `workflow_run_attempts`. An AWS deploy omits those
    fields and is selected by `aws_provider` and `aws_run_id`: a `CodePipeline` execution ID when
    `aws_provider` is `AWS_CODEPIPELINE`, or an Amplify job ID, always a string, when it is
    `AWS_AMPLIFY`. `commit_sha` must be a full 40-character lowercase commit SHA; a branch, tag or
    abbreviated SHA gets 400. Verify is in private beta. An organization outside the beta starts no new
    verification, but this read can still return provider deployment observations and previously
    recorded verifications within the caller's access. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Verify. An unverified entry records a deployment
    without qualifying verification. `recorded: false` or an absent entry means this read returned no
    matching deployment record. It does not show that no deployment happened. A repository outside the
    token's repository restriction or organization returns 404.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit_sha (str): The full 40-character lowercase commit SHA the job deployed. A branch,
             tag or abbreviated SHA is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommitDeployVerifications | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        commit_sha=commit_sha,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
    commit_sha: str,
    *,
    client: AuthenticatedClient,
) -> CommitDeployVerifications | Problem | None:
    """Get Verify results for a commit

     Returns recorded deployments of one exact commit in the repository across the organization's
    environments. Each entry gives its Proofline environment ID, console page when available, and any
    recorded verification state, regression, check results, due times and evidence gaps. Select a GitLab
    deployment by `gitlab_deployment_id` within this project. `gitlab_environment` names its GitLab
    environment. A GitHub deploy is selected by `github_environment`, `deployment_task`,
    `github_deployment_ids`, `workflow_run_id` and `workflow_run_attempts`. An AWS deploy omits those
    fields and is selected by `aws_provider` and `aws_run_id`: a `CodePipeline` execution ID when
    `aws_provider` is `AWS_CODEPIPELINE`, or an Amplify job ID, always a string, when it is
    `AWS_AMPLIFY`. `commit_sha` must be a full 40-character lowercase commit SHA; a branch, tag or
    abbreviated SHA gets 400. Verify is in private beta. An organization outside the beta starts no new
    verification, but this read can still return provider deployment observations and previously
    recorded verifications within the caller's access. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Verify. An unverified entry records a deployment
    without qualifying verification. `recorded: false` or an absent entry means this read returned no
    matching deployment record. It does not show that no deployment happened. A repository outside the
    token's repository restriction or organization returns 404.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit_sha (str): The full 40-character lowercase commit SHA the job deployed. A branch,
             tag or abbreviated SHA is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommitDeployVerifications | Problem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        commit_sha=commit_sha,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    commit_sha: str,
    *,
    client: AuthenticatedClient,
) -> Response[CommitDeployVerifications | Problem]:
    """Get Verify results for a commit

     Returns recorded deployments of one exact commit in the repository across the organization's
    environments. Each entry gives its Proofline environment ID, console page when available, and any
    recorded verification state, regression, check results, due times and evidence gaps. Select a GitLab
    deployment by `gitlab_deployment_id` within this project. `gitlab_environment` names its GitLab
    environment. A GitHub deploy is selected by `github_environment`, `deployment_task`,
    `github_deployment_ids`, `workflow_run_id` and `workflow_run_attempts`. An AWS deploy omits those
    fields and is selected by `aws_provider` and `aws_run_id`: a `CodePipeline` execution ID when
    `aws_provider` is `AWS_CODEPIPELINE`, or an Amplify job ID, always a string, when it is
    `AWS_AMPLIFY`. `commit_sha` must be a full 40-character lowercase commit SHA; a branch, tag or
    abbreviated SHA gets 400. Verify is in private beta. An organization outside the beta starts no new
    verification, but this read can still return provider deployment observations and previously
    recorded verifications within the caller's access. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Verify. An unverified entry records a deployment
    without qualifying verification. `recorded: false` or an absent entry means this read returned no
    matching deployment record. It does not show that no deployment happened. A repository outside the
    token's repository restriction or organization returns 404.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit_sha (str): The full 40-character lowercase commit SHA the job deployed. A branch,
             tag or abbreviated SHA is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommitDeployVerifications | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        commit_sha=commit_sha,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    commit_sha: str,
    *,
    client: AuthenticatedClient,
) -> CommitDeployVerifications | Problem | None:
    """Get Verify results for a commit

     Returns recorded deployments of one exact commit in the repository across the organization's
    environments. Each entry gives its Proofline environment ID, console page when available, and any
    recorded verification state, regression, check results, due times and evidence gaps. Select a GitLab
    deployment by `gitlab_deployment_id` within this project. `gitlab_environment` names its GitLab
    environment. A GitHub deploy is selected by `github_environment`, `deployment_task`,
    `github_deployment_ids`, `workflow_run_id` and `workflow_run_attempts`. An AWS deploy omits those
    fields and is selected by `aws_provider` and `aws_run_id`: a `CodePipeline` execution ID when
    `aws_provider` is `AWS_CODEPIPELINE`, or an Amplify job ID, always a string, when it is
    `AWS_AMPLIFY`. `commit_sha` must be a full 40-character lowercase commit SHA; a branch, tag or
    abbreviated SHA gets 400. Verify is in private beta. An organization outside the beta starts no new
    verification, but this read can still return provider deployment observations and previously
    recorded verifications within the caller's access. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Verify. An unverified entry records a deployment
    without qualifying verification. `recorded: false` or an absent entry means this read returned no
    matching deployment record. It does not show that no deployment happened. A repository outside the
    token's repository restriction or organization returns 404.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit_sha (str): The full 40-character lowercase commit SHA the job deployed. A branch,
             tag or abbreviated SHA is refused.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommitDeployVerifications | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            commit_sha=commit_sha,
            client=client,
        )
    ).parsed
