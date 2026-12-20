from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.integration_revoked import IntegrationRevoked
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    server_id: UUID,
    tool_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/customer-mcp-servers/{server_id}/tools/{tool_id}/approval".format(
            org_id=quote(str(org_id), safe=""),
            server_id=quote(str(server_id), safe=""),
            tool_id=quote(str(tool_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> IntegrationRevoked | Problem:
    if response.status_code == 200:
        response_200 = IntegrationRevoked.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[IntegrationRevoked | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    server_id: UUID,
    tool_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[IntegrationRevoked | Problem]:
    """Revoke approval for a customer MCP tool

     Remove one tool from this server’s allowlist. Requires a fresh administrator browser session
    (integration_trust).

    Args:
        org_id (UUID):
        server_id (UUID):
        tool_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationRevoked | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        server_id=server_id,
        tool_id=tool_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    server_id: UUID,
    tool_id: UUID,
    *,
    client: AuthenticatedClient,
) -> IntegrationRevoked | Problem | None:
    """Revoke approval for a customer MCP tool

     Remove one tool from this server’s allowlist. Requires a fresh administrator browser session
    (integration_trust).

    Args:
        org_id (UUID):
        server_id (UUID):
        tool_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationRevoked | Problem
    """

    return sync_detailed(
        org_id=org_id,
        server_id=server_id,
        tool_id=tool_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    server_id: UUID,
    tool_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[IntegrationRevoked | Problem]:
    """Revoke approval for a customer MCP tool

     Remove one tool from this server’s allowlist. Requires a fresh administrator browser session
    (integration_trust).

    Args:
        org_id (UUID):
        server_id (UUID):
        tool_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[IntegrationRevoked | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        server_id=server_id,
        tool_id=tool_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    server_id: UUID,
    tool_id: UUID,
    *,
    client: AuthenticatedClient,
) -> IntegrationRevoked | Problem | None:
    """Revoke approval for a customer MCP tool

     Remove one tool from this server’s allowlist. Requires a fresh administrator browser session
    (integration_trust).

    Args:
        org_id (UUID):
        server_id (UUID):
        tool_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        IntegrationRevoked | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            server_id=server_id,
            tool_id=tool_id,
            client=client,
        )
    ).parsed
