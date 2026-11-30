from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.repository_address import RepositoryAddress
from ...models.source_provider import SourceProvider
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    full_name: None | str | Unset = UNSET,
    host: None | str | Unset = UNSET,
    object_id: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_full_name: None | str | Unset
    if isinstance(full_name, Unset):
        json_full_name = UNSET
    else:
        json_full_name = full_name
    params["full_name"] = json_full_name

    json_host: None | str | Unset
    if isinstance(host, Unset):
        json_host = UNSET
    else:
        json_host = host
    params["host"] = json_host

    json_object_id: None | str | Unset
    if isinstance(object_id, Unset):
        json_object_id = UNSET
    else:
        json_object_id = object_id
    params["object_id"] = json_object_id

    json_provider: None | str | Unset
    if isinstance(provider, Unset):
        json_provider = UNSET
    elif isinstance(provider, SourceProvider):
        json_provider = provider.value
    else:
        json_provider = provider
    params["provider"] = json_provider

    json_repository_id: None | str | Unset
    if isinstance(repository_id, Unset):
        json_repository_id = UNSET
    elif isinstance(repository_id, UUID):
        json_repository_id = str(repository_id)
    else:
        json_repository_id = repository_id
    params["repository_id"] = json_repository_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{org_id}/repositories/source".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RepositoryAddress:
    if response.status_code == 200:
        response_200 = RepositoryAddress.from_dict(response.json())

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
) -> Response[Problem | RepositoryAddress]:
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
    full_name: None | str | Unset = UNSET,
    host: None | str | Unset = UNSET,
    object_id: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> Response[Problem | RepositoryAddress]:
    """Resolve a source repository

     Resolves a repository UUID, or a provider and registered host with a stable object ID or full
    namespace path, within the calling token's organization and repository grants.

    Args:
        org_id (UUID):
        full_name (None | str | Unset): The full namespace and project name. Requires provider and
            host.
        host (None | str | Unset): The registered provider hostname and optional port.
        object_id (None | str | Unset): An opaque provider ID. Requires provider and host.
        provider (None | SourceProvider | Unset):
        repository_id (None | Unset | UUID): The Proofline repository UUID. Use by itself to
            follow a permalink.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryAddress]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        full_name=full_name,
        host=host,
        object_id=object_id,
        provider=provider,
        repository_id=repository_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    full_name: None | str | Unset = UNSET,
    host: None | str | Unset = UNSET,
    object_id: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> Problem | RepositoryAddress | None:
    """Resolve a source repository

     Resolves a repository UUID, or a provider and registered host with a stable object ID or full
    namespace path, within the calling token's organization and repository grants.

    Args:
        org_id (UUID):
        full_name (None | str | Unset): The full namespace and project name. Requires provider and
            host.
        host (None | str | Unset): The registered provider hostname and optional port.
        object_id (None | str | Unset): An opaque provider ID. Requires provider and host.
        provider (None | SourceProvider | Unset):
        repository_id (None | Unset | UUID): The Proofline repository UUID. Use by itself to
            follow a permalink.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryAddress
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        full_name=full_name,
        host=host,
        object_id=object_id,
        provider=provider,
        repository_id=repository_id,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    full_name: None | str | Unset = UNSET,
    host: None | str | Unset = UNSET,
    object_id: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> Response[Problem | RepositoryAddress]:
    """Resolve a source repository

     Resolves a repository UUID, or a provider and registered host with a stable object ID or full
    namespace path, within the calling token's organization and repository grants.

    Args:
        org_id (UUID):
        full_name (None | str | Unset): The full namespace and project name. Requires provider and
            host.
        host (None | str | Unset): The registered provider hostname and optional port.
        object_id (None | str | Unset): An opaque provider ID. Requires provider and host.
        provider (None | SourceProvider | Unset):
        repository_id (None | Unset | UUID): The Proofline repository UUID. Use by itself to
            follow a permalink.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryAddress]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        full_name=full_name,
        host=host,
        object_id=object_id,
        provider=provider,
        repository_id=repository_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    full_name: None | str | Unset = UNSET,
    host: None | str | Unset = UNSET,
    object_id: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> Problem | RepositoryAddress | None:
    """Resolve a source repository

     Resolves a repository UUID, or a provider and registered host with a stable object ID or full
    namespace path, within the calling token's organization and repository grants.

    Args:
        org_id (UUID):
        full_name (None | str | Unset): The full namespace and project name. Requires provider and
            host.
        host (None | str | Unset): The registered provider hostname and optional port.
        object_id (None | str | Unset): An opaque provider ID. Requires provider and host.
        provider (None | SourceProvider | Unset):
        repository_id (None | Unset | UUID): The Proofline repository UUID. Use by itself to
            follow a permalink.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryAddress
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            full_name=full_name,
            host=host,
            object_id=object_id,
            provider=provider,
            repository_id=repository_id,
        )
    ).parsed
