from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delivery_configuration_v2 import DeliveryConfigurationV2
from ...models.problem import Problem
from ...models.put_delivery_configuration_v2 import PutDeliveryConfigurationV2
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    *,
    body: PutDeliveryConfigurationV2,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-configuration".format(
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
    body: PutDeliveryConfigurationV2,
) -> Response[DeliveryConfigurationV2 | Problem]:
    """Replace an environment's delivery configuration

     Appends a new complete delivery-configuration snapshot for an environment. An empty release label or
    GitHub Environment of a stored target keeps the stored name, and a target whose names you cannot see
    has to be sent that way. Requires a browser session holding the Manage review settings permission.
    Setting or changing a GKE adapter's cluster, endpoint or namespaces needs a fresh administrator who
    can manage cloud connections, as connecting the project does.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (PutDeliveryConfigurationV2):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryConfigurationV2 | Problem]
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
    body: PutDeliveryConfigurationV2,
) -> DeliveryConfigurationV2 | Problem | None:
    """Replace an environment's delivery configuration

     Appends a new complete delivery-configuration snapshot for an environment. An empty release label or
    GitHub Environment of a stored target keeps the stored name, and a target whose names you cannot see
    has to be sent that way. Requires a browser session holding the Manage review settings permission.
    Setting or changing a GKE adapter's cluster, endpoint or namespaces needs a fresh administrator who
    can manage cloud connections, as connecting the project does.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (PutDeliveryConfigurationV2):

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
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PutDeliveryConfigurationV2,
) -> Response[DeliveryConfigurationV2 | Problem]:
    """Replace an environment's delivery configuration

     Appends a new complete delivery-configuration snapshot for an environment. An empty release label or
    GitHub Environment of a stored target keeps the stored name, and a target whose names you cannot see
    has to be sent that way. Requires a browser session holding the Manage review settings permission.
    Setting or changing a GKE adapter's cluster, endpoint or namespaces needs a fresh administrator who
    can manage cloud connections, as connecting the project does.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (PutDeliveryConfigurationV2):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryConfigurationV2 | Problem]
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
    body: PutDeliveryConfigurationV2,
) -> DeliveryConfigurationV2 | Problem | None:
    """Replace an environment's delivery configuration

     Appends a new complete delivery-configuration snapshot for an environment. An empty release label or
    GitHub Environment of a stored target keeps the stored name, and a target whose names you cannot see
    has to be sent that way. Requires a browser session holding the Manage review settings permission.
    Setting or changing a GKE adapter's cluster, endpoint or namespaces needs a fresh administrator who
    can manage cloud connections, as connecting the project does.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (PutDeliveryConfigurationV2):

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
            body=body,
        )
    ).parsed
