from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.organization_api_key_revoked import OrganizationApiKeyRevoked
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    key_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/api-keys/inventory/{key_id}".format(
            org_id=quote(str(org_id), safe=""),
            key_id=quote(str(key_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> OrganizationApiKeyRevoked | Problem:
    if response.status_code == 200:
        response_200 = OrganizationApiKeyRevoked.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[OrganizationApiKeyRevoked | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[OrganizationApiKeyRevoked | Problem]:
    """Revoke any API key in the organization inventory

     Revokes any API key or token belonging to the organization (organization, personal, service-account,
    CLI device, or MCP OAuth grant). Repeating the request for a key already revoked succeeds and
    changes nothing. Requires a fresh browser session of the organization's own administrator; platform
    administrators and API tokens are refused.

    Args:
        org_id (UUID):
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationApiKeyRevoked | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        key_id=key_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> OrganizationApiKeyRevoked | Problem | None:
    """Revoke any API key in the organization inventory

     Revokes any API key or token belonging to the organization (organization, personal, service-account,
    CLI device, or MCP OAuth grant). Repeating the request for a key already revoked succeeds and
    changes nothing. Requires a fresh browser session of the organization's own administrator; platform
    administrators and API tokens are refused.

    Args:
        org_id (UUID):
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationApiKeyRevoked | Problem
    """

    return sync_detailed(
        org_id=org_id,
        key_id=key_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[OrganizationApiKeyRevoked | Problem]:
    """Revoke any API key in the organization inventory

     Revokes any API key or token belonging to the organization (organization, personal, service-account,
    CLI device, or MCP OAuth grant). Repeating the request for a key already revoked succeeds and
    changes nothing. Requires a fresh browser session of the organization's own administrator; platform
    administrators and API tokens are refused.

    Args:
        org_id (UUID):
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationApiKeyRevoked | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        key_id=key_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    key_id: UUID,
    *,
    client: AuthenticatedClient,
) -> OrganizationApiKeyRevoked | Problem | None:
    """Revoke any API key in the organization inventory

     Revokes any API key or token belonging to the organization (organization, personal, service-account,
    CLI device, or MCP OAuth grant). Repeating the request for a key already revoked succeeds and
    changes nothing. Requires a fresh browser session of the organization's own administrator; platform
    administrators and API tokens are refused.

    Args:
        org_id (UUID):
        key_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationApiKeyRevoked | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            key_id=key_id,
            client=client,
        )
    ).parsed
