from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.alarm_watch_scope import AlarmWatchScope
from ...models.alarm_watch_view import AlarmWatchView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    *,
    body: AlarmWatchScope,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/alarm-watch".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AlarmWatchView | Problem:
    if response.status_code == 200:
        response_200 = AlarmWatchView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AlarmWatchView | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AlarmWatchScope,
) -> Response[AlarmWatchView | Problem]:
    """Clear an environment's CloudWatch alarm watch

     Stops reading the environment's CloudWatch alarms in one AWS connection and region. The
    environment's other watches are unchanged. Requires a fresh browser session of an administrator with
    cloud trust permission; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose alarm watch is changed.
        body (AlarmWatchScope): The watch to clear.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlarmWatchView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AlarmWatchScope,
) -> AlarmWatchView | Problem | None:
    """Clear an environment's CloudWatch alarm watch

     Stops reading the environment's CloudWatch alarms in one AWS connection and region. The
    environment's other watches are unchanged. Requires a fresh browser session of an administrator with
    cloud trust permission; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose alarm watch is changed.
        body (AlarmWatchScope): The watch to clear.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlarmWatchView | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AlarmWatchScope,
) -> Response[AlarmWatchView | Problem]:
    """Clear an environment's CloudWatch alarm watch

     Stops reading the environment's CloudWatch alarms in one AWS connection and region. The
    environment's other watches are unchanged. Requires a fresh browser session of an administrator with
    cloud trust permission; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose alarm watch is changed.
        body (AlarmWatchScope): The watch to clear.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlarmWatchView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AlarmWatchScope,
) -> AlarmWatchView | Problem | None:
    """Clear an environment's CloudWatch alarm watch

     Stops reading the environment's CloudWatch alarms in one AWS connection and region. The
    environment's other watches are unchanged. Requires a fresh browser session of an administrator with
    cloud trust permission; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose alarm watch is changed.
        body (AlarmWatchScope): The watch to clear.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlarmWatchView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
            body=body,
        )
    ).parsed
