from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delivery_configuration_v2 import DeliveryConfigurationV2
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-configuration".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeliveryConfigurationV2 | Problem:
    if response.status_code == 200:
        response_200 = DeliveryConfigurationV2.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeliveryConfigurationV2 | Problem]:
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
) -> Response[DeliveryConfigurationV2 | Problem]:
    """Read an environment's delivery configuration

     Returns the latest immutable typed delivery-configuration snapshot for an environment. A target
    whose repository you cannot read on its source host, or whose access cannot be confirmed, has an
    empty release label and GitHub Environment. Requires a browser session with access to the
    organization or an unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryConfigurationV2 | Problem]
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
) -> DeliveryConfigurationV2 | Problem | None:
    """Read an environment's delivery configuration

     Returns the latest immutable typed delivery-configuration snapshot for an environment. A target
    whose repository you cannot read on its source host, or whose access cannot be confirmed, has an
    empty release label and GitHub Environment. Requires a browser session with access to the
    organization or an unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryConfigurationV2 | Problem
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
) -> Response[DeliveryConfigurationV2 | Problem]:
    """Read an environment's delivery configuration

     Returns the latest immutable typed delivery-configuration snapshot for an environment. A target
    whose repository you cannot read on its source host, or whose access cannot be confirmed, has an
    empty release label and GitHub Environment. Requires a browser session with access to the
    organization or an unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryConfigurationV2 | Problem]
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
) -> DeliveryConfigurationV2 | Problem | None:
    """Read an environment's delivery configuration

     Returns the latest immutable typed delivery-configuration snapshot for an environment. A target
    whose repository you cannot read on its source host, or whose access cannot be confirmed, has an
    empty release label and GitHub Environment. Requires a browser session with access to the
    organization or an unrestricted org:read bearer.

    Args:
        org_id (UUID):
        env_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryConfigurationV2 | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
        )
    ).parsed
