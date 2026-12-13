from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.effective_configuration import EffectiveConfiguration
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    repository_id: None | Unset | UUID = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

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
        "url": "/v2/orgs/{org_id}/config/effective".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EffectiveConfiguration | Problem:
    if response.status_code == 200:
        response_200 = EffectiveConfiguration.from_dict(response.json())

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

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EffectiveConfiguration | Problem]:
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
    repository_id: None | Unset | UUID = UNSET,
) -> Response[EffectiveConfiguration | Problem]:
    """Read effective settings and the layer that supplied each

     Resolves built-in defaults, the enterprise and organization documents, the repository's stored
    settings and its `.proofline.yaml` at the pinned default-branch commit, in that order. Each setting
    names its source layer, a file's path, commit and line, and the layer that locks it. Omit
    repository_id for the organization's view, which needs access to every repository. A repository view
    returns 503 until its file has a verified capture.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EffectiveConfiguration | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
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
    repository_id: None | Unset | UUID = UNSET,
) -> EffectiveConfiguration | Problem | None:
    """Read effective settings and the layer that supplied each

     Resolves built-in defaults, the enterprise and organization documents, the repository's stored
    settings and its `.proofline.yaml` at the pinned default-branch commit, in that order. Each setting
    names its source layer, a file's path, commit and line, and the layer that locks it. Omit
    repository_id for the organization's view, which needs access to every repository. A repository view
    returns 503 until its file has a verified capture.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EffectiveConfiguration | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        repository_id=repository_id,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    repository_id: None | Unset | UUID = UNSET,
) -> Response[EffectiveConfiguration | Problem]:
    """Read effective settings and the layer that supplied each

     Resolves built-in defaults, the enterprise and organization documents, the repository's stored
    settings and its `.proofline.yaml` at the pinned default-branch commit, in that order. Each setting
    names its source layer, a file's path, commit and line, and the layer that locks it. Omit
    repository_id for the organization's view, which needs access to every repository. A repository view
    returns 503 until its file has a verified capture.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EffectiveConfiguration | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repository_id=repository_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    repository_id: None | Unset | UUID = UNSET,
) -> EffectiveConfiguration | Problem | None:
    """Read effective settings and the layer that supplied each

     Resolves built-in defaults, the enterprise and organization documents, the repository's stored
    settings and its `.proofline.yaml` at the pinned default-branch commit, in that order. Each setting
    names its source layer, a file's path, commit and line, and the layer that locks it. Omit
    repository_id for the organization's view, which needs access to every repository. A repository view
    returns 503 until its file has a verified capture.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EffectiveConfiguration | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            repository_id=repository_id,
        )
    ).parsed
