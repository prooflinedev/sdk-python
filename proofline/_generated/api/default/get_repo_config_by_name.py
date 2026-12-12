from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration import Configuration
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    explain: bool | Unset = False,
    repository: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["explain"] = explain

    params["repository"] = repository

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/repos/config".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Configuration | Problem:
    if response.status_code == 200:
        response_200 = Configuration.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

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
) -> Response[Configuration | Problem]:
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
    explain: bool | Unset = False,
    repository: str,
) -> Response[Configuration | Problem]:
    """Get a repository's configuration by name

     Selects one repository by its full repository path, including any subgroups, within the organization
    and the caller's repository grant. The token's creator needs read access to the repository on its
    provider. An unknown, ambiguous or unreadable path returns `not_found`. The configuration document,
    `explain` option and revision validator are the same as for the repository ID read.

    Args:
        org_id (UUID):
        explain (bool | Unset): Also return the source of each effective value. Default: False.
        repository (str): Full repository path, including any subgroups (for example,
            `group/subgroup/project`).
             The repository must be within the caller's grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Configuration | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        explain=explain,
        repository=repository,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    explain: bool | Unset = False,
    repository: str,
) -> Configuration | Problem | None:
    """Get a repository's configuration by name

     Selects one repository by its full repository path, including any subgroups, within the organization
    and the caller's repository grant. The token's creator needs read access to the repository on its
    provider. An unknown, ambiguous or unreadable path returns `not_found`. The configuration document,
    `explain` option and revision validator are the same as for the repository ID read.

    Args:
        org_id (UUID):
        explain (bool | Unset): Also return the source of each effective value. Default: False.
        repository (str): Full repository path, including any subgroups (for example,
            `group/subgroup/project`).
             The repository must be within the caller's grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Configuration | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        explain=explain,
        repository=repository,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    explain: bool | Unset = False,
    repository: str,
) -> Response[Configuration | Problem]:
    """Get a repository's configuration by name

     Selects one repository by its full repository path, including any subgroups, within the organization
    and the caller's repository grant. The token's creator needs read access to the repository on its
    provider. An unknown, ambiguous or unreadable path returns `not_found`. The configuration document,
    `explain` option and revision validator are the same as for the repository ID read.

    Args:
        org_id (UUID):
        explain (bool | Unset): Also return the source of each effective value. Default: False.
        repository (str): Full repository path, including any subgroups (for example,
            `group/subgroup/project`).
             The repository must be within the caller's grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Configuration | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        explain=explain,
        repository=repository,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    explain: bool | Unset = False,
    repository: str,
) -> Configuration | Problem | None:
    """Get a repository's configuration by name

     Selects one repository by its full repository path, including any subgroups, within the organization
    and the caller's repository grant. The token's creator needs read access to the repository on its
    provider. An unknown, ambiguous or unreadable path returns `not_found`. The configuration document,
    `explain` option and revision validator are the same as for the repository ID read.

    Args:
        org_id (UUID):
        explain (bool | Unset): Also return the source of each effective value. Default: False.
        repository (str): Full repository path, including any subgroups (for example,
            `group/subgroup/project`).
             The repository must be within the caller's grant.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Configuration | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            explain=explain,
            repository=repository,
        )
    ).parsed
