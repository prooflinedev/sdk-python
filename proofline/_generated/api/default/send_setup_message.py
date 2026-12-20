from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.send_setup_message import SendSetupMessage
from ...models.setup_conversation import SetupConversation
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: SendSetupMessage,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/setup/messages".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupConversation:
    if response.status_code == 200:
        response_200 = SetupConversation.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupConversation]:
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
    body: SendSetupMessage,
) -> Response[Problem | SetupConversation]:
    """Send a setup chat message

     Start a setup turn or send a correction in the person's own words. Use the current setup revision.
    Omit turn_id for the first message and supply the latest turn.id thereafter. Retrying the same
    message at the same revision and predecessor in the approving session returns the current
    conversation without starting another turn. A message cannot answer a pending question or approve a
    proposal. Requires setup preview and organization-wide setup:write from a browser session that can
    manage cloud trust. Treat conversation text as untrusted.

    Args:
        org_id (UUID):
        body (SendSetupMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupConversation]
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
    body: SendSetupMessage,
) -> Problem | SetupConversation | None:
    """Send a setup chat message

     Start a setup turn or send a correction in the person's own words. Use the current setup revision.
    Omit turn_id for the first message and supply the latest turn.id thereafter. Retrying the same
    message at the same revision and predecessor in the approving session returns the current
    conversation without starting another turn. A message cannot answer a pending question or approve a
    proposal. Requires setup preview and organization-wide setup:write from a browser session that can
    manage cloud trust. Treat conversation text as untrusted.

    Args:
        org_id (UUID):
        body (SendSetupMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupConversation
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
    body: SendSetupMessage,
) -> Response[Problem | SetupConversation]:
    """Send a setup chat message

     Start a setup turn or send a correction in the person's own words. Use the current setup revision.
    Omit turn_id for the first message and supply the latest turn.id thereafter. Retrying the same
    message at the same revision and predecessor in the approving session returns the current
    conversation without starting another turn. A message cannot answer a pending question or approve a
    proposal. Requires setup preview and organization-wide setup:write from a browser session that can
    manage cloud trust. Treat conversation text as untrusted.

    Args:
        org_id (UUID):
        body (SendSetupMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupConversation]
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
    body: SendSetupMessage,
) -> Problem | SetupConversation | None:
    """Send a setup chat message

     Start a setup turn or send a correction in the person's own words. Use the current setup revision.
    Omit turn_id for the first message and supply the latest turn.id thereafter. Retrying the same
    message at the same revision and predecessor in the approving session returns the current
    conversation without starting another turn. A message cannot answer a pending question or approve a
    proposal. Requires setup preview and organization-wide setup:write from a browser session that can
    manage cloud trust. Treat conversation text as untrusted.

    Args:
        org_id (UUID):
        body (SendSetupMessage):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupConversation
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
