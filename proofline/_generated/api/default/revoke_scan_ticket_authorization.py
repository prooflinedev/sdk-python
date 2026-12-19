from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.revoked_scan_ticket_authorization import RevokedScanTicketAuthorization
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/scan-ticket-authorization".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RevokedScanTicketAuthorization:
    if response.status_code == 200:
        response_200 = RevokedScanTicketAuthorization.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RevokedScanTicketAuthorization]:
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
) -> Response[Problem | RevokedScanTicketAuthorization]:
    """Revoke a repository's ticket authorization

     Revokes a repository's saved authorization for automatic environment-check tickets. Repeating the
    request when no grant is live succeeds and changes nothing. Requires a fresh browser session of a
    repository settings administrator or a GitLab root Owner; API tokens and setup tokens are refused.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RevokedScanTicketAuthorization]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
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
) -> Problem | RevokedScanTicketAuthorization | None:
    """Revoke a repository's ticket authorization

     Revokes a repository's saved authorization for automatic environment-check tickets. Repeating the
    request when no grant is live succeeds and changes nothing. Requires a fresh browser session of a
    repository settings administrator or a GitLab root Owner; API tokens and setup tokens are refused.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RevokedScanTicketAuthorization
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | RevokedScanTicketAuthorization]:
    """Revoke a repository's ticket authorization

     Revokes a repository's saved authorization for automatic environment-check tickets. Repeating the
    request when no grant is live succeeds and changes nothing. Requires a fresh browser session of a
    repository settings administrator or a GitLab root Owner; API tokens and setup tokens are refused.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RevokedScanTicketAuthorization]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | RevokedScanTicketAuthorization | None:
    """Revoke a repository's ticket authorization

     Revokes a repository's saved authorization for automatic environment-check tickets. Repeating the
    request when no grant is live succeeds and changes nothing. Requires a fresh browser session of a
    repository settings administrator or a GitLab root Owner; API tokens and setup tokens are refused.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RevokedScanTicketAuthorization
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
        )
    ).parsed
