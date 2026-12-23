from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.investigations_channel_update import InvestigationsChannelUpdate
from ...models.investigations_channel_view import InvestigationsChannelView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    *,
    body: InvestigationsChannelUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/investigations-channel".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: InvestigationsChannelUpdate,
) -> Response[InvestigationsChannelView | Problem]:
    """Set an environment's investigations channel

     Saves the Slack channel for this environment's alert investigations in place of the organization's
    channel. Proofline answers questions in that channel for this environment. Requires an organization
    administrator with a fresh browser session and admission to the Investigations private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier override and is
    recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.
        body (InvestigationsChannelUpdate): The Slack channel the environment's alert
            investigations post to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvestigationsChannelView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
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
    body: InvestigationsChannelUpdate,
) -> InvestigationsChannelView | Problem | None:
    """Set an environment's investigations channel

     Saves the Slack channel for this environment's alert investigations in place of the organization's
    channel. Proofline answers questions in that channel for this environment. Requires an organization
    administrator with a fresh browser session and admission to the Investigations private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier override and is
    recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.
        body (InvestigationsChannelUpdate): The Slack channel the environment's alert
            investigations post to.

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
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvestigationsChannelUpdate,
) -> Response[InvestigationsChannelView | Problem]:
    """Set an environment's investigations channel

     Saves the Slack channel for this environment's alert investigations in place of the organization's
    channel. Proofline answers questions in that channel for this environment. Requires an organization
    administrator with a fresh browser session and admission to the Investigations private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier override and is
    recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.
        body (InvestigationsChannelUpdate): The Slack channel the environment's alert
            investigations post to.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvestigationsChannelView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: InvestigationsChannelUpdate,
) -> InvestigationsChannelView | Problem | None:
    """Set an environment's investigations channel

     Saves the Slack channel for this environment's alert investigations in place of the organization's
    channel. Proofline answers questions in that channel for this environment. Requires an organization
    administrator with a fresh browser session and admission to the Investigations private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier override and is
    recorded in the audit log.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose investigations channel is read or changed.
        body (InvestigationsChannelUpdate): The Slack channel the environment's alert
            investigations post to.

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
            body=body,
        )
    ).parsed
