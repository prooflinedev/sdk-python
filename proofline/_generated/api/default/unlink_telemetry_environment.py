from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.telemetry_connection_view import TelemetryConnectionView
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    connection_id: UUID,
    environment_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/telemetry-connections/{connection_id}/environments/{environment_id}".format(
            org_id=quote(str(org_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
            environment_id=quote(str(environment_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | TelemetryConnectionView:
    if response.status_code == 200:
        response_200 = TelemetryConnectionView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | TelemetryConnectionView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    connection_id: UUID,
    environment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | TelemetryConnectionView]:
    """Unlink a telemetry connection from an environment

     Only an organization administrator with a fresh browser session can make this change. You can unlink
    an environment after access to Investigations ends.

    Args:
        org_id (UUID):
        connection_id (UUID):
        environment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TelemetryConnectionView]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        environment_id=environment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    connection_id: UUID,
    environment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | TelemetryConnectionView | None:
    """Unlink a telemetry connection from an environment

     Only an organization administrator with a fresh browser session can make this change. You can unlink
    an environment after access to Investigations ends.

    Args:
        org_id (UUID):
        connection_id (UUID):
        environment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TelemetryConnectionView
    """

    return sync_detailed(
        org_id=org_id,
        connection_id=connection_id,
        environment_id=environment_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    connection_id: UUID,
    environment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | TelemetryConnectionView]:
    """Unlink a telemetry connection from an environment

     Only an organization administrator with a fresh browser session can make this change. You can unlink
    an environment after access to Investigations ends.

    Args:
        org_id (UUID):
        connection_id (UUID):
        environment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TelemetryConnectionView]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        environment_id=environment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    connection_id: UUID,
    environment_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | TelemetryConnectionView | None:
    """Unlink a telemetry connection from an environment

     Only an organization administrator with a fresh browser session can make this change. You can unlink
    an environment after access to Investigations ends.

    Args:
        org_id (UUID):
        connection_id (UUID):
        environment_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TelemetryConnectionView
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            connection_id=connection_id,
            environment_id=environment_id,
            client=client,
        )
    ).parsed
