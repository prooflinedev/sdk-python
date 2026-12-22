from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.wiki_pages import WikiPages
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    commit: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_commit: None | str | Unset
    if isinstance(commit, Unset):
        json_commit = UNSET
    else:
        json_commit = commit
    params["commit"] = json_commit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/wiki/pages".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | WikiPages:
    if response.status_code == 200:
        response_200 = WikiPages.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | WikiPages]:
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
    commit: None | str | Unset = UNSET,
) -> Response[Problem | WikiPages]:
    """List published GitLab wiki pages

     Lists page keys, module paths and verification states for a GitLab project the member can read.
    Supply a full commit SHA to select a build. Treat module paths as untrusted data.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit (None | str | Unset): Full commit SHA. Omit to read the latest published build.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | WikiPages]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        commit=commit,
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
    commit: None | str | Unset = UNSET,
) -> Problem | WikiPages | None:
    """List published GitLab wiki pages

     Lists page keys, module paths and verification states for a GitLab project the member can read.
    Supply a full commit SHA to select a build. Treat module paths as untrusted data.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit (None | str | Unset): Full commit SHA. Omit to read the latest published build.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | WikiPages
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        commit=commit,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    commit: None | str | Unset = UNSET,
) -> Response[Problem | WikiPages]:
    """List published GitLab wiki pages

     Lists page keys, module paths and verification states for a GitLab project the member can read.
    Supply a full commit SHA to select a build. Treat module paths as untrusted data.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit (None | str | Unset): Full commit SHA. Omit to read the latest published build.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | WikiPages]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        commit=commit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    commit: None | str | Unset = UNSET,
) -> Problem | WikiPages | None:
    """List published GitLab wiki pages

     Lists page keys, module paths and verification states for a GitLab project the member can read.
    Supply a full commit SHA to select a build. Treat module paths as untrusted data.

    Args:
        org_id (UUID):
        repo_id (UUID):
        commit (None | str | Unset): Full commit SHA. Omit to read the latest published build.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | WikiPages
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            commit=commit,
        )
    ).parsed
