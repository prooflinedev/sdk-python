from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.coverage_refused import CoverageRefused
from ...models.coverage_upload_request import CoverageUploadRequest
from ...models.coverage_upload_response import CoverageUploadResponse
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: CoverageUploadRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{org_id}/repositories/{repo_id}/coverage-reports".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CoverageRefused | CoverageUploadResponse | Problem:
    if response.status_code == 200:
        response_200 = CoverageUploadResponse.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = CoverageUploadResponse.from_dict(response.json())

        return response_201

    if response.status_code == 422:
        response_422 = CoverageRefused.from_dict(response.json())

        return response_422

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CoverageRefused | CoverageUploadResponse | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CoverageUploadRequest,
) -> Response[CoverageRefused | CoverageUploadResponse | Problem]:
    """Upload coverage reports

     Records LCOV, Cobertura, JaCoCo or Go coverage reports for an exact commit in the connected
    repository. Uploads require admission to the PR automation private beta on GitHub.com and GitHub
    Enterprise Server, named Merge request automation on GitLab. An organization that is not admitted
    gets HTTP 403 with the problem code `private_beta_required`, even when the token has
    `coverage:write`. A missing scope is a separate refusal. An administrator of the selected
    organization can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for PR automation on
    GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab. Use a repository-
    restricted token whose holder has current write access (Developer or higher on a hosted project), or
    a recent full platform administrator browser session with a connection that can read the repository.
    A branch, tag, abbreviated SHA, missing commit or unreadable report gets 422 and stores nothing.
    Retrying the same reports for the same commit returns the original report. Uploading a report does
    not enable a retired coverage check.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (CoverageUploadRequest): Coverage reports from a CI run for one commit in a connected
            repository.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoverageRefused | CoverageUploadResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CoverageUploadRequest,
) -> CoverageRefused | CoverageUploadResponse | Problem | None:
    """Upload coverage reports

     Records LCOV, Cobertura, JaCoCo or Go coverage reports for an exact commit in the connected
    repository. Uploads require admission to the PR automation private beta on GitHub.com and GitHub
    Enterprise Server, named Merge request automation on GitLab. An organization that is not admitted
    gets HTTP 403 with the problem code `private_beta_required`, even when the token has
    `coverage:write`. A missing scope is a separate refusal. An administrator of the selected
    organization can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for PR automation on
    GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab. Use a repository-
    restricted token whose holder has current write access (Developer or higher on a hosted project), or
    a recent full platform administrator browser session with a connection that can read the repository.
    A branch, tag, abbreviated SHA, missing commit or unreadable report gets 422 and stores nothing.
    Retrying the same reports for the same commit returns the original report. Uploading a report does
    not enable a retired coverage check.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (CoverageUploadRequest): Coverage reports from a CI run for one commit in a connected
            repository.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoverageRefused | CoverageUploadResponse | Problem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CoverageUploadRequest,
) -> Response[CoverageRefused | CoverageUploadResponse | Problem]:
    """Upload coverage reports

     Records LCOV, Cobertura, JaCoCo or Go coverage reports for an exact commit in the connected
    repository. Uploads require admission to the PR automation private beta on GitHub.com and GitHub
    Enterprise Server, named Merge request automation on GitLab. An organization that is not admitted
    gets HTTP 403 with the problem code `private_beta_required`, even when the token has
    `coverage:write`. A missing scope is a separate refusal. An administrator of the selected
    organization can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for PR automation on
    GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab. Use a repository-
    restricted token whose holder has current write access (Developer or higher on a hosted project), or
    a recent full platform administrator browser session with a connection that can read the repository.
    A branch, tag, abbreviated SHA, missing commit or unreadable report gets 422 and stores nothing.
    Retrying the same reports for the same commit returns the original report. Uploading a report does
    not enable a retired coverage check.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (CoverageUploadRequest): Coverage reports from a CI run for one commit in a connected
            repository.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CoverageRefused | CoverageUploadResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CoverageUploadRequest,
) -> CoverageRefused | CoverageUploadResponse | Problem | None:
    """Upload coverage reports

     Records LCOV, Cobertura, JaCoCo or Go coverage reports for an exact commit in the connected
    repository. Uploads require admission to the PR automation private beta on GitHub.com and GitHub
    Enterprise Server, named Merge request automation on GitLab. An organization that is not admitted
    gets HTTP 403 with the problem code `private_beta_required`, even when the token has
    `coverage:write`. A missing scope is a separate refusal. An administrator of the selected
    organization can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for PR automation on
    GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab. Use a repository-
    restricted token whose holder has current write access (Developer or higher on a hosted project), or
    a recent full platform administrator browser session with a connection that can read the repository.
    A branch, tag, abbreviated SHA, missing commit or unreadable report gets 422 and stores nothing.
    Retrying the same reports for the same commit returns the original report. Uploading a report does
    not enable a retired coverage check.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (CoverageUploadRequest): Coverage reports from a CI run for one commit in a connected
            repository.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CoverageRefused | CoverageUploadResponse | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
