from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cloud_build_binding_retired import CloudBuildBindingRetired
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/cloud-build-bindings/{binding_id}".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            binding_id=quote(str(binding_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CloudBuildBindingRetired | Problem:
    if response.status_code == 200:
        response_200 = CloudBuildBindingRetired.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CloudBuildBindingRetired | Problem]:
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
) -> Response[CloudBuildBindingRetired | Problem]:
    """Retire a Cloud Build deployment gate binding

     Retire an existing Cloud Build deployment gate binding for an environment. Requires a fresh full
    browser session for an organization administrator.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudBuildBindingRetired | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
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
) -> CloudBuildBindingRetired | Problem | None:
    """Retire a Cloud Build deployment gate binding

     Retire an existing Cloud Build deployment gate binding for an environment. Requires a fresh full
    browser session for an organization administrator.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudBuildBindingRetired | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CloudBuildBindingRetired | Problem]:
    """Retire a Cloud Build deployment gate binding

     Retire an existing Cloud Build deployment gate binding for an environment. Requires a fresh full
    browser session for an organization administrator.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudBuildBindingRetired | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        binding_id=binding_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    binding_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CloudBuildBindingRetired | Problem | None:
    """Retire a Cloud Build deployment gate binding

     Retire an existing Cloud Build deployment gate binding for an environment. Requires a fresh full
    browser session for an organization administrator.

    Args:
        org_id (UUID):
        env_id (UUID):
        binding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudBuildBindingRetired | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            binding_id=binding_id,
            client=client,
        )
    ).parsed
