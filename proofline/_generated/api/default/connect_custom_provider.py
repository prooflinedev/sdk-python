from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.connect_custom_provider import ConnectCustomProvider
from ...models.custom_provider_connection import CustomProviderConnection
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: ConnectCustomProvider,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/custom-provider".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CustomProviderConnection | Problem:
    if response.status_code == 200:
        response_200 = CustomProviderConnection.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CustomProviderConnection | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectCustomProvider,
) -> Response[CustomProviderConnection | Problem]:
    """Connect a custom model provider

     Validates, probes and stores a custom OpenAI-compatible model provider connection and its write-only
    API key. Requires a browser session holding the Manage models permission.

    Connecting a new API base requires admission to the Custom providers private beta. Rotating the key
    at the saved endpoint requires no admission. The base must be a public HTTPS address, and the
    connection test still applies.

    Without the required admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Custom providers.

    Args:
        org_id (UUID):
        body (ConnectCustomProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomProviderConnection | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectCustomProvider,
) -> CustomProviderConnection | Problem | None:
    """Connect a custom model provider

     Validates, probes and stores a custom OpenAI-compatible model provider connection and its write-only
    API key. Requires a browser session holding the Manage models permission.

    Connecting a new API base requires admission to the Custom providers private beta. Rotating the key
    at the saved endpoint requires no admission. The base must be a public HTTPS address, and the
    connection test still applies.

    Without the required admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Custom providers.

    Args:
        org_id (UUID):
        body (ConnectCustomProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomProviderConnection | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectCustomProvider,
) -> Response[CustomProviderConnection | Problem]:
    """Connect a custom model provider

     Validates, probes and stores a custom OpenAI-compatible model provider connection and its write-only
    API key. Requires a browser session holding the Manage models permission.

    Connecting a new API base requires admission to the Custom providers private beta. Rotating the key
    at the saved endpoint requires no admission. The base must be a public HTTPS address, and the
    connection test still applies.

    Without the required admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Custom providers.

    Args:
        org_id (UUID):
        body (ConnectCustomProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomProviderConnection | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConnectCustomProvider,
) -> CustomProviderConnection | Problem | None:
    """Connect a custom model provider

     Validates, probes and stores a custom OpenAI-compatible model provider connection and its write-only
    API key. Requires a browser session holding the Manage models permission.

    Connecting a new API base requires admission to the Custom providers private beta. Rotating the key
    at the saved endpoint requires no admission. The base must be a public HTTPS address, and the
    connection test still applies.

    Without the required admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Custom providers.

    Args:
        org_id (UUID):
        body (ConnectCustomProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomProviderConnection | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
