from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.postgres_catalog_binding_disabled import PostgresCatalogBindingDisabled
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/postgres-catalog-bindings/{binding_id}".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            binding_id=quote(str(binding_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PostgresCatalogBindingDisabled | Problem:
    if response.status_code == 200:
        response_200 = PostgresCatalogBindingDisabled.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 412:
        response_412 = Problem.from_dict(response.json())

        return response_412

    if response.status_code == 428:
        response_428 = Problem.from_dict(response.json())

        return response_428

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PostgresCatalogBindingDisabled | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
    if_match: str,
) -> Response[PostgresCatalogBindingDisabled | Problem]:
    """Disable a PostgreSQL catalog binding

     Stops accepting catalog uploads for the binding and stops its migration checks. Its uploads and
    check rows are kept. Send the listed revision in If-Match; repeating a completed disable with that
    revision returns the same receipt. Requires an organization administrator in a fresh browser
    session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostgresCatalogBindingDisabled | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        if_match=if_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
    if_match: str,
) -> PostgresCatalogBindingDisabled | Problem | None:
    """Disable a PostgreSQL catalog binding

     Stops accepting catalog uploads for the binding and stops its migration checks. Its uploads and
    check rows are kept. Send the listed revision in If-Match; repeating a completed disable with that
    revision returns the same receipt. Requires an organization administrator in a fresh browser
    session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostgresCatalogBindingDisabled | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        client=client,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
    if_match: str,
) -> Response[PostgresCatalogBindingDisabled | Problem]:
    """Disable a PostgreSQL catalog binding

     Stops accepting catalog uploads for the binding and stops its migration checks. Its uploads and
    check rows are kept. Send the listed revision in If-Match; repeating a completed disable with that
    revision returns the same receipt. Requires an organization administrator in a fresh browser
    session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PostgresCatalogBindingDisabled | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
    if_match: str,
) -> PostgresCatalogBindingDisabled | Problem | None:
    """Disable a PostgreSQL catalog binding

     Stops accepting catalog uploads for the binding and stops its migration checks. Its uploads and
    check rows are kept. Send the listed revision in If-Match; repeating a completed disable with that
    revision returns the same receipt. Requires an organization administrator in a fresh browser
    session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PostgresCatalogBindingDisabled | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            binding_id=binding_id,
            client=client,
            if_match=if_match,
        )
    ).parsed
