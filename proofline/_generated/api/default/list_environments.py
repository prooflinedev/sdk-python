from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.environment_list_response import EnvironmentListResponse
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/environments".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvironmentListResponse | Problem:
    if response.status_code == 200:
        response_200 = EnvironmentListResponse.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnvironmentListResponse | Problem]:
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
) -> Response[EnvironmentListResponse | Problem]:
    """List environments with cloud connections, repositories, and Kian sync status

     Lists active environments for the organization with their linked AWS, GCP, and Azure cloud
    connections, bound repositories, and latest Kian inventory sync status. Reports COMPLETE only when a
    qualified kian_inventory_sync_results receipt was recorded at or after
    kian_authority_environments.recorded_at. Requires an organization session or unrestricted org:read
    bearer.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentListResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnvironmentListResponse | Problem | None:
    """List environments with cloud connections, repositories, and Kian sync status

     Lists active environments for the organization with their linked AWS, GCP, and Azure cloud
    connections, bound repositories, and latest Kian inventory sync status. Reports COMPLETE only when a
    qualified kian_inventory_sync_results receipt was recorded at or after
    kian_authority_environments.recorded_at. Requires an organization session or unrestricted org:read
    bearer.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentListResponse | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnvironmentListResponse | Problem]:
    """List environments with cloud connections, repositories, and Kian sync status

     Lists active environments for the organization with their linked AWS, GCP, and Azure cloud
    connections, bound repositories, and latest Kian inventory sync status. Reports COMPLETE only when a
    qualified kian_inventory_sync_results receipt was recorded at or after
    kian_authority_environments.recorded_at. Requires an organization session or unrestricted org:read
    bearer.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentListResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnvironmentListResponse | Problem | None:
    """List environments with cloud connections, repositories, and Kian sync status

     Lists active environments for the organization with their linked AWS, GCP, and Azure cloud
    connections, bound repositories, and latest Kian inventory sync status. Reports COMPLETE only when a
    qualified kian_inventory_sync_results receipt was recorded at or after
    kian_authority_environments.recorded_at. Requires an organization session or unrestricted org:read
    bearer.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentListResponse | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
