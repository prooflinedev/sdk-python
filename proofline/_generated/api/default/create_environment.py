from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_environment import CreateEnvironment
from ...models.created_environment import CreatedEnvironment
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: CreateEnvironment,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/environments".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CreatedEnvironment | Problem:
    if response.status_code == 200:
        response_200 = CreatedEnvironment.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CreatedEnvironment | Problem]:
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
    body: CreateEnvironment,
) -> Response[CreatedEnvironment | Problem]:
    """Create an environment

     Requires an unrestricted setup:write token with cloud:connect from a current administrator who can
    read every repository. Reuse request_id to replay the original creation. A different request for an
    existing key returns 409. A missing grant returns setup_permission_required with sign_in_url.

    Args:
        org_id (UUID):
        body (CreateEnvironment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedEnvironment | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEnvironment,
) -> CreatedEnvironment | Problem | None:
    """Create an environment

     Requires an unrestricted setup:write token with cloud:connect from a current administrator who can
    read every repository. Reuse request_id to replay the original creation. A different request for an
    existing key returns 409. A missing grant returns setup_permission_required with sign_in_url.

    Args:
        org_id (UUID):
        body (CreateEnvironment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedEnvironment | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEnvironment,
) -> Response[CreatedEnvironment | Problem]:
    """Create an environment

     Requires an unrestricted setup:write token with cloud:connect from a current administrator who can
    read every repository. Reuse request_id to replay the original creation. A different request for an
    existing key returns 409. A missing grant returns setup_permission_required with sign_in_url.

    Args:
        org_id (UUID):
        body (CreateEnvironment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedEnvironment | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateEnvironment,
) -> CreatedEnvironment | Problem | None:
    """Create an environment

     Requires an unrestricted setup:write token with cloud:connect from a current administrator who can
    read every repository. Reuse request_id to replay the original creation. A different request for an
    existing key returns 409. A missing grant returns setup_permission_required with sign_in_url.

    Args:
        org_id (UUID):
        body (CreateEnvironment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedEnvironment | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
