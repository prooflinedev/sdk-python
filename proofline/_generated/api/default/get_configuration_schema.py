from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_schema import ConfigurationSchema
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/config/schema".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | ConfigurationSchema | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationSchema.from_dict(response.json())

        return response_200

    if response.status_code == 304:
        response_304 = cast(Any, None)
        return response_304

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Any | ConfigurationSchema | Problem]:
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
    if_none_match: str | Unset = UNSET,
) -> Response[Any | ConfigurationSchema | Problem]:
    """Read the settings registry

     Returns every setting with its layers, default, JSON Schema, approval category and whether
    `.proofline.yaml` may set it, plus the schema of each layer's document. The registry is the same for
    every organization. Its revision changes with any declaration or default.

    Args:
        org_id (UUID):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConfigurationSchema | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        if_none_match=if_none_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    if_none_match: str | Unset = UNSET,
) -> Any | ConfigurationSchema | Problem | None:
    """Read the settings registry

     Returns every setting with its layers, default, JSON Schema, approval category and whether
    `.proofline.yaml` may set it, plus the schema of each layer's document. The registry is the same for
    every organization. Its revision changes with any declaration or default.

    Args:
        org_id (UUID):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConfigurationSchema | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    if_none_match: str | Unset = UNSET,
) -> Response[Any | ConfigurationSchema | Problem]:
    """Read the settings registry

     Returns every setting with its layers, default, JSON Schema, approval category and whether
    `.proofline.yaml` may set it, plus the schema of each layer's document. The registry is the same for
    every organization. Its revision changes with any declaration or default.

    Args:
        org_id (UUID):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ConfigurationSchema | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    if_none_match: str | Unset = UNSET,
) -> Any | ConfigurationSchema | Problem | None:
    """Read the settings registry

     Returns every setting with its layers, default, JSON Schema, approval category and whether
    `.proofline.yaml` may set it, plus the schema of each layer's document. The registry is the same for
    every organization. Its revision changes with any declaration or default.

    Args:
        org_id (UUID):
        if_none_match (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ConfigurationSchema | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            if_none_match=if_none_match,
        )
    ).parsed
