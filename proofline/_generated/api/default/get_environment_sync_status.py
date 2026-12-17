from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.environment_sync_status_response import EnvironmentSyncStatusResponse
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/sync-status".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnvironmentSyncStatusResponse | Problem:
    if response.status_code == 200:
        response_200 = EnvironmentSyncStatusResponse.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnvironmentSyncStatusResponse | Problem]:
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
) -> Response[EnvironmentSyncStatusResponse | Problem]:
    """Read an environment's Kian inventory sync status

     Returns one active environment's linked AWS, GCP, and Azure cloud connections, bound repositories,
    and latest Kian inventory sync receipt (NOT_STARTED, RUNNING, COMPLETE, or FAILED, with resource
    count and timestamp). Reports COMPLETE only when a qualified kian_inventory_sync_results receipt was
    recorded at or after kian_authority_environments.recorded_at. Requires an organization session or
    unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentSyncStatusResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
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
) -> EnvironmentSyncStatusResponse | Problem | None:
    """Read an environment's Kian inventory sync status

     Returns one active environment's linked AWS, GCP, and Azure cloud connections, bound repositories,
    and latest Kian inventory sync receipt (NOT_STARTED, RUNNING, COMPLETE, or FAILED, with resource
    count and timestamp). Reports COMPLETE only when a qualified kian_inventory_sync_results receipt was
    recorded at or after kian_authority_environments.recorded_at. Requires an organization session or
    unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentSyncStatusResponse | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnvironmentSyncStatusResponse | Problem]:
    """Read an environment's Kian inventory sync status

     Returns one active environment's linked AWS, GCP, and Azure cloud connections, bound repositories,
    and latest Kian inventory sync receipt (NOT_STARTED, RUNNING, COMPLETE, or FAILED, with resource
    count and timestamp). Reports COMPLETE only when a qualified kian_inventory_sync_results receipt was
    recorded at or after kian_authority_environments.recorded_at. Requires an organization session or
    unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentSyncStatusResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnvironmentSyncStatusResponse | Problem | None:
    """Read an environment's Kian inventory sync status

     Returns one active environment's linked AWS, GCP, and Azure cloud connections, bound repositories,
    and latest Kian inventory sync receipt (NOT_STARTED, RUNNING, COMPLETE, or FAILED, with resource
    count and timestamp). Reports COMPLETE only when a qualified kian_inventory_sync_results receipt was
    recorded at or after kian_authority_environments.recorded_at. Requires an organization session or
    unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentSyncStatusResponse | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
        )
    ).parsed
