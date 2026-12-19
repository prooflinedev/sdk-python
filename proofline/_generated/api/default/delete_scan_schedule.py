from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.scan_schedule_deleted import ScanScheduleDeleted
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    schedule_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/scan-schedules/{schedule_id}".format(
            org_id=quote(str(org_id), safe=""),
            schedule_id=quote(str(schedule_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ScanScheduleDeleted:
    if response.status_code == 200:
        response_200 = ScanScheduleDeleted.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ScanScheduleDeleted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ScanScheduleDeleted]:
    """Remove a retained legacy whole-repository review schedule

     Removes a whole-repository review schedule retained from before the organization used scheduled
    reviews. Its past runs are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ScanScheduleDeleted]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        schedule_id=schedule_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ScanScheduleDeleted | None:
    """Remove a retained legacy whole-repository review schedule

     Removes a whole-repository review schedule retained from before the organization used scheduled
    reviews. Its past runs are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ScanScheduleDeleted
    """

    return sync_detailed(
        org_id=org_id,
        schedule_id=schedule_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ScanScheduleDeleted]:
    """Remove a retained legacy whole-repository review schedule

     Removes a whole-repository review schedule retained from before the organization used scheduled
    reviews. Its past runs are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ScanScheduleDeleted]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        schedule_id=schedule_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    schedule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ScanScheduleDeleted | None:
    """Remove a retained legacy whole-repository review schedule

     Removes a whole-repository review schedule retained from before the organization used scheduled
    reviews. Its past runs are kept. A repository's current scheduled reviews change through `PATCH
    /v2/orgs/{org_id}/repos/{repo_id}/config` instead. Takes a browser session.

    Args:
        org_id (UUID):
        schedule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ScanScheduleDeleted
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            schedule_id=schedule_id,
            client=client,
        )
    ).parsed
