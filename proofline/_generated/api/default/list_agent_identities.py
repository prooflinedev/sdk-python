from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agent_identities import AgentIdentities
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/agent-identities".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentIdentities | Problem:
    if response.status_code == 200:
        response_200 = AgentIdentities.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentIdentities | Problem]:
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
) -> Response[AgentIdentities | Problem]:
    """List declared agent identities

     Returns the agent-signals catalog version, digest and entries, the latest revision of each agent
    identity the organization declared, the organization's declaration revision (0 before the first),
    and the bot accounts that authored its pull requests without an active declaration. A bearer needs
    unrestricted org:read. Reads only. Organizations whose repositories are not on GitHub get 409.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentIdentities | Problem]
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
) -> AgentIdentities | Problem | None:
    """List declared agent identities

     Returns the agent-signals catalog version, digest and entries, the latest revision of each agent
    identity the organization declared, the organization's declaration revision (0 before the first),
    and the bot accounts that authored its pull requests without an active declaration. A bearer needs
    unrestricted org:read. Reads only. Organizations whose repositories are not on GitHub get 409.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentIdentities | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AgentIdentities | Problem]:
    """List declared agent identities

     Returns the agent-signals catalog version, digest and entries, the latest revision of each agent
    identity the organization declared, the organization's declaration revision (0 before the first),
    and the bot accounts that authored its pull requests without an active declaration. A bearer needs
    unrestricted org:read. Reads only. Organizations whose repositories are not on GitHub get 409.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentIdentities | Problem]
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
) -> AgentIdentities | Problem | None:
    """List declared agent identities

     Returns the agent-signals catalog version, digest and entries, the latest revision of each agent
    identity the organization declared, the organization's declaration revision (0 before the first),
    and the bot accounts that authored its pull requests without an active declaration. A bearer needs
    unrestricted org:read. Reads only. Organizations whose repositories are not on GitHub get 409.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentIdentities | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
