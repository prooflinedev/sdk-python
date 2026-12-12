from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.repository_scan_ticket_authorization import RepositoryScanTicketAuthorization
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/scan-ticket-authorization".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RepositoryScanTicketAuthorization:
    if response.status_code == 200:
        response_200 = RepositoryScanTicketAuthorization.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RepositoryScanTicketAuthorization]:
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
) -> Response[Problem | RepositoryScanTicketAuthorization]:
    """Read a repository's ticket authorization

     Returns the repository's retained environment check ticket authorization, or null in the
    authorization field when none is saved. A retained authorization is a record that an authorized
    administrator can read or revoke. Proofline no longer grants new environment check ticket
    authorizations or files tickets from them. Repository restrictions apply.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryScanTicketAuthorization]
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
) -> Problem | RepositoryScanTicketAuthorization | None:
    """Read a repository's ticket authorization

     Returns the repository's retained environment check ticket authorization, or null in the
    authorization field when none is saved. A retained authorization is a record that an authorized
    administrator can read or revoke. Proofline no longer grants new environment check ticket
    authorizations or files tickets from them. Repository restrictions apply.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryScanTicketAuthorization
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
) -> Response[Problem | RepositoryScanTicketAuthorization]:
    """Read a repository's ticket authorization

     Returns the repository's retained environment check ticket authorization, or null in the
    authorization field when none is saved. A retained authorization is a record that an authorized
    administrator can read or revoke. Proofline no longer grants new environment check ticket
    authorizations or files tickets from them. Repository restrictions apply.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryScanTicketAuthorization]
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
) -> Problem | RepositoryScanTicketAuthorization | None:
    """Read a repository's ticket authorization

     Returns the repository's retained environment check ticket authorization, or null in the
    authorization field when none is saved. A retained authorization is a record that an authorized
    administrator can read or revoke. Proofline no longer grants new environment check ticket
    authorizations or files tickets from them. Repository restrictions apply.

    Args:
        org_id (UUID):
        repo_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryScanTicketAuthorization
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
        )
    ).parsed
