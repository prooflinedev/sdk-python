from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delivery_stall_threshold import DeliveryStallThreshold
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-stall-threshold".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeliveryStallThreshold | Problem:
    if response.status_code == 200:
        response_200 = DeliveryStallThreshold.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeliveryStallThreshold | Problem]:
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
) -> Response[DeliveryStallThreshold | Problem]:
    """Clear an environment's delivery-stall threshold

     Removes an environment's own delivery-stall threshold so it inherits the organization's default.
    Requires `MANAGE_ENVIRONMENTS`.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery-stall threshold is updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryStallThreshold | Problem]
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
) -> DeliveryStallThreshold | Problem | None:
    """Clear an environment's delivery-stall threshold

     Removes an environment's own delivery-stall threshold so it inherits the organization's default.
    Requires `MANAGE_ENVIRONMENTS`.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery-stall threshold is updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryStallThreshold | Problem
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
) -> Response[DeliveryStallThreshold | Problem]:
    """Clear an environment's delivery-stall threshold

     Removes an environment's own delivery-stall threshold so it inherits the organization's default.
    Requires `MANAGE_ENVIRONMENTS`.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery-stall threshold is updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryStallThreshold | Problem]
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
) -> DeliveryStallThreshold | Problem | None:
    """Clear an environment's delivery-stall threshold

     Removes an environment's own delivery-stall threshold so it inherits the organization's default.
    Requires `MANAGE_ENVIRONMENTS`.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery-stall threshold is updated.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryStallThreshold | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
        )
    ).parsed
