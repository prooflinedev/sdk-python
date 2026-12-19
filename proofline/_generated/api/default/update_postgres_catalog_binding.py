from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.postgres_catalog_binding_settings import PostgresCatalogBindingSettings
from ...models.problem import Problem
from ...models.revisioned_postgres_catalog_binding import RevisionedPostgresCatalogBinding
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    body: PostgresCatalogBindingSettings,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/postgres-catalog-bindings/{binding_id}".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            binding_id=quote(str(binding_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RevisionedPostgresCatalogBinding:
    if response.status_code == 200:
        response_200 = RevisionedPostgresCatalogBinding.from_dict(response.json())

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
) -> Response[Problem | RevisionedPostgresCatalogBinding]:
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
    body: PostgresCatalogBindingSettings,
    if_match: str,
) -> Response[Problem | RevisionedPostgresCatalogBinding]:
    """Change a PostgreSQL catalog binding's settings

     Changes the default schema, transaction setting, connection demand or migrations directory of an
    enabled binding and keeps its ID, uploads and checks. An absent field keeps its value and null
    clears a nullable one. Send the listed revision in If-Match. Requires an organization administrator
    in a fresh browser session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):
        body (PostgresCatalogBindingSettings): The settings to change. An absent field keeps its
            value and `null` clears
             a nullable one; the repository, workflow and branch stay as registered.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RevisionedPostgresCatalogBinding]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        body=body,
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
    body: PostgresCatalogBindingSettings,
    if_match: str,
) -> Problem | RevisionedPostgresCatalogBinding | None:
    """Change a PostgreSQL catalog binding's settings

     Changes the default schema, transaction setting, connection demand or migrations directory of an
    enabled binding and keeps its ID, uploads and checks. An absent field keeps its value and null
    clears a nullable one. Send the listed revision in If-Match. Requires an organization administrator
    in a fresh browser session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):
        body (PostgresCatalogBindingSettings): The settings to change. An absent field keeps its
            value and `null` clears
             a nullable one; the repository, workflow and branch stay as registered.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RevisionedPostgresCatalogBinding
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        client=client,
        body=body,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostgresCatalogBindingSettings,
    if_match: str,
) -> Response[Problem | RevisionedPostgresCatalogBinding]:
    """Change a PostgreSQL catalog binding's settings

     Changes the default schema, transaction setting, connection demand or migrations directory of an
    enabled binding and keeps its ID, uploads and checks. An absent field keeps its value and null
    clears a nullable one. Send the listed revision in If-Match. Requires an organization administrator
    in a fresh browser session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):
        body (PostgresCatalogBindingSettings): The settings to change. An absent field keeps its
            value and `null` clears
             a nullable one; the repository, workflow and branch stay as registered.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RevisionedPostgresCatalogBinding]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        body=body,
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
    body: PostgresCatalogBindingSettings,
    if_match: str,
) -> Problem | RevisionedPostgresCatalogBinding | None:
    """Change a PostgreSQL catalog binding's settings

     Changes the default schema, transaction setting, connection demand or migrations directory of an
    enabled binding and keeps its ID, uploads and checks. An absent field keeps its value and null
    clears a nullable one. Send the listed revision in If-Match. Requires an organization administrator
    in a fresh browser session; a bearer, agent or setup token gets not_authorized.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):
        if_match (str):
        body (PostgresCatalogBindingSettings): The settings to change. An absent field keeps its
            value and `null` clears
             a nullable one; the repository, workflow and branch stay as registered.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RevisionedPostgresCatalogBinding
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            binding_id=binding_id,
            client=client,
            body=body,
            if_match=if_match,
        )
    ).parsed
