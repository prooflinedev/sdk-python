from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.existing_problem_channel_update import ExistingProblemChannelUpdate
from ...models.existing_problem_channel_view import ExistingProblemChannelView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: ExistingProblemChannelUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/existing-problems/channel".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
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
    body: ExistingProblemChannelUpdate,
) -> Response[ExistingProblemChannelView | Problem]:
    """Set the New problems channel

     Saves the Slack channel for new problems found by environment checks. Requires an organization
    administrator with a fresh browser session and admission to the Scheduled scans private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Scheduled scans. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier channel, resumes
    posting after a clear and queues one catch-up for current problems without a notice. Proofline
    records the save in the audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.
        body (ExistingProblemChannelUpdate): The Slack channel new problems are posted to, in the
             organization's connected workspace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExistingProblemChannelView | Problem]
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
    body: ExistingProblemChannelUpdate,
) -> ExistingProblemChannelView | Problem | None:
    """Set the New problems channel

     Saves the Slack channel for new problems found by environment checks. Requires an organization
    administrator with a fresh browser session and admission to the Scheduled scans private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Scheduled scans. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier channel, resumes
    posting after a clear and queues one catch-up for current problems without a notice. Proofline
    records the save in the audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.
        body (ExistingProblemChannelUpdate): The Slack channel new problems are posted to, in the
             organization's connected workspace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ExistingProblemChannelView | Problem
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
    body: ExistingProblemChannelUpdate,
) -> Response[ExistingProblemChannelView | Problem]:
    """Set the New problems channel

     Saves the Slack channel for new problems found by environment checks. Requires an organization
    administrator with a fresh browser session and admission to the Scheduled scans private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Scheduled scans. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier channel, resumes
    posting after a clear and queues one catch-up for current problems without a notice. Proofline
    records the save in the audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.
        body (ExistingProblemChannelUpdate): The Slack channel new problems are posted to, in the
             organization's connected workspace.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ExistingProblemChannelView | Problem]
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
    body: ExistingProblemChannelUpdate,
) -> ExistingProblemChannelView | Problem | None:
    """Set the New problems channel

     Saves the Slack channel for new problems found by environment checks. Requires an organization
    administrator with a fresh browser session and admission to the Scheduled scans private beta.
    Proofline refuses bearer, agent and setup tokens. If admission is missing, the save returns 403 with
    `private_beta_required` before contacting Slack. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Scheduled scans. If the organization has no Slack
    connection, it returns 409 with `slack_connection_required`. Before saving, Proofline asks Slack to
    verify that the channel is active and belongs only to the connected workspace. The Proofline app
    must have joined the channel and be able to read it. The save replaces any earlier channel, resumes
    posting after a clear and queues one catch-up for current problems without a notice. Proofline
    records the save in the audit log.

    Args:
        org_id (UUID): Organization whose existing-problems channel is changed.
        body (ExistingProblemChannelUpdate): The Slack channel new problems are posted to, in the
             organization's connected workspace.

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
            body=body,
        )
    ).parsed
