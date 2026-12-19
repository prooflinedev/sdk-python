from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.existing_problem_channel_view import ExistingProblemChannelView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/existing-problems/channel".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ExistingProblemChannelView | Problem:
    if response.status_code == 200:
        response_200 = ExistingProblemChannelView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ExistingProblemChannelView | Problem]:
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
) -> Response[ExistingProblemChannelView | Problem]:
    """Clear the New problems channel

     Removes the saved New problems channel and stops posting: notices, follow-ups and catch-ups that
    have not been sent yet post nothing, and the Inbox no longer shows the setup task that asks for a
    channel until one is saved again. Requires an organization administrator with a fresh browser
    session, and requires neither the Scheduled scans nor the Slack private beta, so an administrator
    can withdraw saved delivery after either beta ends; bearer, agent and setup tokens are refused.
    Returns the cleared channel view whether or not a channel was saved; removing one is recorded in the
    audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExistingProblemChannelView | Problem]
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
) -> ExistingProblemChannelView | Problem | None:
    """Clear the New problems channel

     Removes the saved New problems channel and stops posting: notices, follow-ups and catch-ups that
    have not been sent yet post nothing, and the Inbox no longer shows the setup task that asks for a
    channel until one is saved again. Requires an organization administrator with a fresh browser
    session, and requires neither the Scheduled scans nor the Slack private beta, so an administrator
    can withdraw saved delivery after either beta ends; bearer, agent and setup tokens are refused.
    Returns the cleared channel view whether or not a channel was saved; removing one is recorded in the
    audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExistingProblemChannelView | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ExistingProblemChannelView | Problem]:
    """Clear the New problems channel

     Removes the saved New problems channel and stops posting: notices, follow-ups and catch-ups that
    have not been sent yet post nothing, and the Inbox no longer shows the setup task that asks for a
    channel until one is saved again. Requires an organization administrator with a fresh browser
    session, and requires neither the Scheduled scans nor the Slack private beta, so an administrator
    can withdraw saved delivery after either beta ends; bearer, agent and setup tokens are refused.
    Returns the cleared channel view whether or not a channel was saved; removing one is recorded in the
    audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExistingProblemChannelView | Problem]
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
) -> ExistingProblemChannelView | Problem | None:
    """Clear the New problems channel

     Removes the saved New problems channel and stops posting: notices, follow-ups and catch-ups that
    have not been sent yet post nothing, and the Inbox no longer shows the setup task that asks for a
    channel until one is saved again. Requires an organization administrator with a fresh browser
    session, and requires neither the Scheduled scans nor the Slack private beta, so an administrator
    can withdraw saved delivery after either beta ends; bearer, agent and setup tokens are refused.
    Returns the cleared channel view whether or not a channel was saved; removing one is recorded in the
    audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExistingProblemChannelView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
