from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.premerge_check import PremergeCheck
from ...models.problem import Problem
from ...models.update_premerge_check import UpdatePremergeCheck
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    slug: str,
    *,
    body: UpdatePremergeCheck,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/premerge-checks/{slug}".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
            slug=quote(str(slug), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PremergeCheck | Problem:
    if response.status_code == 200:
        response_200 = PremergeCheck.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PremergeCheck | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    repo_id: UUID,
    slug: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePremergeCheck,
) -> Response[PremergeCheck | Problem]:
    """Save a repository pre-merge check

     Creates or updates a repository pre-merge check. Requires a full browser session. On GitHub, you
    must be a repository administrator or a recently authenticated organization administrator. On
    GitLab, you must be a recently authenticated organization administrator and a verified root group
    Owner with read access to the selected project. Enabling a check or editing an active check requires
    admission to the private beta. Without admission, these saves return 403 with
    `private_beta_required`. An authorized administrator can still disable a saved check. Workspace
    lists this beta as Merge request automation for GitLab and PR automation for GitHub.com and GitHub
    Enterprise Server. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Then
    select Request access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        slug (str):
        body (UpdatePremergeCheck):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PremergeCheck | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        slug=slug,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
    slug: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePremergeCheck,
) -> PremergeCheck | Problem | None:
    """Save a repository pre-merge check

     Creates or updates a repository pre-merge check. Requires a full browser session. On GitHub, you
    must be a repository administrator or a recently authenticated organization administrator. On
    GitLab, you must be a recently authenticated organization administrator and a verified root group
    Owner with read access to the selected project. Enabling a check or editing an active check requires
    admission to the private beta. Without admission, these saves return 403 with
    `private_beta_required`. An authorized administrator can still disable a saved check. Workspace
    lists this beta as Merge request automation for GitLab and PR automation for GitHub.com and GitHub
    Enterprise Server. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Then
    select Request access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        slug (str):
        body (UpdatePremergeCheck):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PremergeCheck | Problem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        slug=slug,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    slug: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePremergeCheck,
) -> Response[PremergeCheck | Problem]:
    """Save a repository pre-merge check

     Creates or updates a repository pre-merge check. Requires a full browser session. On GitHub, you
    must be a repository administrator or a recently authenticated organization administrator. On
    GitLab, you must be a recently authenticated organization administrator and a verified root group
    Owner with read access to the selected project. Enabling a check or editing an active check requires
    admission to the private beta. Without admission, these saves return 403 with
    `private_beta_required`. An authorized administrator can still disable a saved check. Workspace
    lists this beta as Merge request automation for GitLab and PR automation for GitHub.com and GitHub
    Enterprise Server. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Then
    select Request access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        slug (str):
        body (UpdatePremergeCheck):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PremergeCheck | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        slug=slug,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    slug: str,
    *,
    client: AuthenticatedClient,
    body: UpdatePremergeCheck,
) -> PremergeCheck | Problem | None:
    """Save a repository pre-merge check

     Creates or updates a repository pre-merge check. Requires a full browser session. On GitHub, you
    must be a repository administrator or a recently authenticated organization administrator. On
    GitLab, you must be a recently authenticated organization administrator and a verified root group
    Owner with read access to the selected project. Enabling a check or editing an active check requires
    admission to the private beta. Without admission, these saves return 403 with
    `private_beta_required`. An authorized administrator can still disable a saved check. Workspace
    lists this beta as Merge request automation for GitLab and PR automation for GitHub.com and GitHub
    Enterprise Server. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Then
    select Request access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        slug (str):
        body (UpdatePremergeCheck):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PremergeCheck | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            slug=slug,
            client=client,
            body=body,
        )
    ).parsed
