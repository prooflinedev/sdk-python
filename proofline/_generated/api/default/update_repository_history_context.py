from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.history_context_update import HistoryContextUpdate
from ...models.history_context_view import HistoryContextView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: HistoryContextUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/history-context".format(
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
) -> HistoryContextView | Problem:
    if response.status_code == 200:
        response_200 = HistoryContextView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[HistoryContextView | Problem]:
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
    body: HistoryContextUpdate,
) -> Response[HistoryContextView | Problem]:
    """Update or purge repository pull request history

     Updates pull request history mode for a repository or purges stored history content while keeping
    recorded reviews and findings intact. Takes a browser session of a fresh administrator.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (HistoryContextUpdate): A change to one repository's history setting. `purge` expires
            every
             stored text of the repository and is accepted only with `DISABLED`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HistoryContextView | Problem]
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
    body: HistoryContextUpdate,
) -> HistoryContextView | Problem | None:
    """Update or purge repository pull request history

     Updates pull request history mode for a repository or purges stored history content while keeping
    recorded reviews and findings intact. Takes a browser session of a fresh administrator.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (HistoryContextUpdate): A change to one repository's history setting. `purge` expires
            every
             stored text of the repository and is accepted only with `DISABLED`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HistoryContextView | Problem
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
    body: HistoryContextUpdate,
) -> Response[HistoryContextView | Problem]:
    """Update or purge repository pull request history

     Updates pull request history mode for a repository or purges stored history content while keeping
    recorded reviews and findings intact. Takes a browser session of a fresh administrator.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (HistoryContextUpdate): A change to one repository's history setting. `purge` expires
            every
             stored text of the repository and is accepted only with `DISABLED`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HistoryContextView | Problem]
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
    body: HistoryContextUpdate,
) -> HistoryContextView | Problem | None:
    """Update or purge repository pull request history

     Updates pull request history mode for a repository or purges stored history content while keeping
    recorded reviews and findings intact. Takes a browser session of a fresh administrator.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (HistoryContextUpdate): A change to one repository's history setting. `purge` expires
            every
             stored text of the repository and is accepted only with `DISABLED`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HistoryContextView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
