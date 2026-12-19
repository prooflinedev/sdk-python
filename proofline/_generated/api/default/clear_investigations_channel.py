from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.investigations_channel_view import InvestigationsChannelView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/investigations-channel".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> InvestigationsChannelView | Problem:
    if response.status_code == 200:
        response_200 = InvestigationsChannelView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[InvestigationsChannelView | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[InvestigationsChannelView | Problem]:
    """Clear an environment's investigations channel

     Removes the environment's saved investigations channel, so its alert investigations post to the
    organization's configured Slack channel again. Requires an organization administrator with a fresh
    browser session, and does not require the Investigations private beta; bearer, agent and setup
    tokens are refused. Returns the cleared channel view whether or not an override was saved; removing
    one is recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvestigationsChannelView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
) -> InvestigationsChannelView | Problem | None:
    """Clear an environment's investigations channel

     Removes the environment's saved investigations channel, so its alert investigations post to the
    organization's configured Slack channel again. Requires an organization administrator with a fresh
    browser session, and does not require the Investigations private beta; bearer, agent and setup
    tokens are refused. Returns the cleared channel view whether or not an override was saved; removing
    one is recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvestigationsChannelView | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[InvestigationsChannelView | Problem]:
    """Clear an environment's investigations channel

     Removes the environment's saved investigations channel, so its alert investigations post to the
    organization's configured Slack channel again. Requires an organization administrator with a fresh
    browser session, and does not require the Investigations private beta; bearer, agent and setup
    tokens are refused. Returns the cleared channel view whether or not an override was saved; removing
    one is recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvestigationsChannelView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
) -> InvestigationsChannelView | Problem | None:
    """Clear an environment's investigations channel

     Removes the environment's saved investigations channel, so its alert investigations post to the
    organization's configured Slack channel again. Requires an organization administrator with a fresh
    browser session, and does not require the Investigations private beta; bearer, agent and setup
    tokens are refused. Returns the cleared channel view whether or not an override was saved; removing
    one is recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvestigationsChannelView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
        )
    ).parsed
