from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.approved_organizations import ApprovedOrganizations
from ...models.problem import Problem
from ...types import Response


def _get_kwargs() -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs",
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApprovedOrganizations | Problem:
    if response.status_code == 200:
        response_200 = ApprovedOrganizations.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ApprovedOrganizations | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApprovedOrganizations | Problem]:
    """List approved organizations

     Lists only the organizations the member connection can currently use, with their source, granted
    scopes and browser delegation state. Use the shared MCP resource audience for OAuth. No organization
    or person selector is accepted. When delegation ends, reconnect to restore setup or configuration.
    Review access continues under the existing review grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovedOrganizations | Problem]
    """

    kwargs = _get_kwargs()

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
) -> ApprovedOrganizations | Problem | None:
    """List approved organizations

     Lists only the organizations the member connection can currently use, with their source, granted
    scopes and browser delegation state. Use the shared MCP resource audience for OAuth. No organization
    or person selector is accepted. When delegation ends, reconnect to restore setup or configuration.
    Review access continues under the existing review grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovedOrganizations | Problem
    """

    return sync_detailed(
        client=client,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
) -> Response[ApprovedOrganizations | Problem]:
    """List approved organizations

     Lists only the organizations the member connection can currently use, with their source, granted
    scopes and browser delegation state. Use the shared MCP resource audience for OAuth. No organization
    or person selector is accepted. When delegation ends, reconnect to restore setup or configuration.
    Review access continues under the existing review grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovedOrganizations | Problem]
    """

    kwargs = _get_kwargs()

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
) -> ApprovedOrganizations | Problem | None:
    """List approved organizations

     Lists only the organizations the member connection can currently use, with their source, granted
    scopes and browser delegation state. Use the shared MCP resource audience for OAuth. No organization
    or person selector is accepted. When delegation ends, reconnect to restore setup or configuration.
    Review access continues under the existing review grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovedOrganizations | Problem
    """

    return (
        await asyncio_detailed(
            client=client,
        )
    ).parsed
