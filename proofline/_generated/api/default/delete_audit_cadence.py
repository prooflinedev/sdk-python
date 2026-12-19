from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.audit_cadence_deleted import AuditCadenceDeleted
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    cadence_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/audit-cadences/{cadence_id}".format(
            org_id=quote(str(org_id), safe=""),
            cadence_id=quote(str(cadence_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AuditCadenceDeleted | Problem:
    if response.status_code == 200:
        response_200 = AuditCadenceDeleted.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AuditCadenceDeleted | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    cadence_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AuditCadenceDeleted | Problem]:
    """Remove a retained legacy scheduled review of code

     Removes a scheduled review of code retained from before the organization used scheduled reviews. Its
    past reviews are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        cadence_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditCadenceDeleted | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cadence_id=cadence_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    cadence_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AuditCadenceDeleted | Problem | None:
    """Remove a retained legacy scheduled review of code

     Removes a scheduled review of code retained from before the organization used scheduled reviews. Its
    past reviews are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        cadence_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditCadenceDeleted | Problem
    """

    return sync_detailed(
        org_id=org_id,
        cadence_id=cadence_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    cadence_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AuditCadenceDeleted | Problem]:
    """Remove a retained legacy scheduled review of code

     Removes a scheduled review of code retained from before the organization used scheduled reviews. Its
    past reviews are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        cadence_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditCadenceDeleted | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cadence_id=cadence_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    cadence_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AuditCadenceDeleted | Problem | None:
    """Remove a retained legacy scheduled review of code

     Removes a scheduled review of code retained from before the organization used scheduled reviews. Its
    past reviews are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        cadence_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditCadenceDeleted | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            cadence_id=cadence_id,
            client=client,
        )
    ).parsed
