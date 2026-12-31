from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cloud_monitoring_intake_page import CloudMonitoringIntakePage
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    connection_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/connections/{connection_id}/cloud-monitoring-intakes".format(
            org_id=quote(str(org_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CloudMonitoringIntakePage | Problem:
    if response.status_code == 200:
        response_200 = CloudMonitoringIntakePage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CloudMonitoringIntakePage | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[CloudMonitoringIntakePage | Problem]:
    """List a Google Cloud connection's alarm intakes

     Lists the unrevoked Cloud Monitoring alert intakes of one recorded Google Cloud connection, oldest
    first, each with its newest refusal of the last 7 days. An intake's credential is shown once at
    creation and is never listed. A browser needs the organization administrator permission; an API
    token with org:read reads only while the person who granted it administers the organization. A token
    limited to some repositories is refused. A connection outside the organization or of another
    provider returns not_found. Each page contains at most 100 intakes. Follow next_cursor.

    Args:
        org_id (UUID):
        connection_id (UUID): Recorded connection ID of the route's provider.
        cursor (None | str | Unset): Continue from the previous page's next_cursor.
        limit (int | None | Unset): Maximum number of intakes, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudMonitoringIntakePage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> CloudMonitoringIntakePage | Problem | None:
    """List a Google Cloud connection's alarm intakes

     Lists the unrevoked Cloud Monitoring alert intakes of one recorded Google Cloud connection, oldest
    first, each with its newest refusal of the last 7 days. An intake's credential is shown once at
    creation and is never listed. A browser needs the organization administrator permission; an API
    token with org:read reads only while the person who granted it administers the organization. A token
    limited to some repositories is refused. A connection outside the organization or of another
    provider returns not_found. Each page contains at most 100 intakes. Follow next_cursor.

    Args:
        org_id (UUID):
        connection_id (UUID): Recorded connection ID of the route's provider.
        cursor (None | str | Unset): Continue from the previous page's next_cursor.
        limit (int | None | Unset): Maximum number of intakes, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudMonitoringIntakePage | Problem
    """

    return sync_detailed(
        org_id=org_id,
        connection_id=connection_id,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[CloudMonitoringIntakePage | Problem]:
    """List a Google Cloud connection's alarm intakes

     Lists the unrevoked Cloud Monitoring alert intakes of one recorded Google Cloud connection, oldest
    first, each with its newest refusal of the last 7 days. An intake's credential is shown once at
    creation and is never listed. A browser needs the organization administrator permission; an API
    token with org:read reads only while the person who granted it administers the organization. A token
    limited to some repositories is refused. A connection outside the organization or of another
    provider returns not_found. Each page contains at most 100 intakes. Follow next_cursor.

    Args:
        org_id (UUID):
        connection_id (UUID): Recorded connection ID of the route's provider.
        cursor (None | str | Unset): Continue from the previous page's next_cursor.
        limit (int | None | Unset): Maximum number of intakes, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudMonitoringIntakePage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> CloudMonitoringIntakePage | Problem | None:
    """List a Google Cloud connection's alarm intakes

     Lists the unrevoked Cloud Monitoring alert intakes of one recorded Google Cloud connection, oldest
    first, each with its newest refusal of the last 7 days. An intake's credential is shown once at
    creation and is never listed. A browser needs the organization administrator permission; an API
    token with org:read reads only while the person who granted it administers the organization. A token
    limited to some repositories is refused. A connection outside the organization or of another
    provider returns not_found. Each page contains at most 100 intakes. Follow next_cursor.

    Args:
        org_id (UUID):
        connection_id (UUID): Recorded connection ID of the route's provider.
        cursor (None | str | Unset): Continue from the previous page's next_cursor.
        limit (int | None | Unset): Maximum number of intakes, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudMonitoringIntakePage | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            connection_id=connection_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
