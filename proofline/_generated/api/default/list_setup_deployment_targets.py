from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.setup_deployment_targets_response import SetupDeploymentTargetsResponse
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/setup/deployment-targets".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupDeploymentTargetsResponse:
    if response.status_code == 200:
        response_200 = SetupDeploymentTargetsResponse.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupDeploymentTargetsResponse]:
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
) -> Response[Problem | SetupDeploymentTargetsResponse]:
    """List per-repository setup deployment targets

     Returns each readable connected repository's recorded setup deployment target (`supported_cloud`,
    named `other_host`, `nothing_deployed`, or `later`) together with the server-evaluated `finished_as`
    status. Requires an organization administrator browser session or an organization-wide `setup:write`
    grant with a live approving administrator session. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupDeploymentTargetsResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | SetupDeploymentTargetsResponse | None:
    """List per-repository setup deployment targets

     Returns each readable connected repository's recorded setup deployment target (`supported_cloud`,
    named `other_host`, `nothing_deployed`, or `later`) together with the server-evaluated `finished_as`
    status. Requires an organization administrator browser session or an organization-wide `setup:write`
    grant with a live approving administrator session. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupDeploymentTargetsResponse
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | SetupDeploymentTargetsResponse]:
    """List per-repository setup deployment targets

     Returns each readable connected repository's recorded setup deployment target (`supported_cloud`,
    named `other_host`, `nothing_deployed`, or `later`) together with the server-evaluated `finished_as`
    status. Requires an organization administrator browser session or an organization-wide `setup:write`
    grant with a live approving administrator session. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupDeploymentTargetsResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | SetupDeploymentTargetsResponse | None:
    """List per-repository setup deployment targets

     Returns each readable connected repository's recorded setup deployment target (`supported_cloud`,
    named `other_host`, `nothing_deployed`, or `later`) together with the server-evaluated `finished_as`
    status. Requires an organization administrator browser session or an organization-wide `setup:write`
    grant with a live approving administrator session. Reads only.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupDeploymentTargetsResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
