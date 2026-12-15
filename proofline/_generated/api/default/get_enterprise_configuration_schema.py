from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_schema import ConfigurationSchema
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    enterprise: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/enterprises/{enterprise}/config/schema".format(
            enterprise=quote(str(enterprise), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigurationSchema | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationSchema.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConfigurationSchema | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ConfigurationSchema | Problem]:
    """Read the settings registry for an enterprise

     Returns each setting's default, layers and JSON Schema and the schema of each layer's document. The
    registry is the same for all enterprises and organizations. An enterprise administrator's session or
    an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationSchema | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
) -> ConfigurationSchema | Problem | None:
    """Read the settings registry for an enterprise

     Returns each setting's default, layers and JSON Schema and the schema of each layer's document. The
    registry is the same for all enterprises and organizations. An enterprise administrator's session or
    an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationSchema | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        client=client,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ConfigurationSchema | Problem]:
    """Read the settings registry for an enterprise

     Returns each setting's default, layers and JSON Schema and the schema of each layer's document. The
    registry is the same for all enterprises and organizations. An enterprise administrator's session or
    an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationSchema | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
) -> ConfigurationSchema | Problem | None:
    """Read the settings registry for an enterprise

     Returns each setting's default, layers and JSON Schema and the schema of each layer's document. The
    registry is the same for all enterprises and organizations. An enterprise administrator's session or
    an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationSchema | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            client=client,
        )
    ).parsed
