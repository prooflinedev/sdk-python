from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.ticket_destination import TicketDestination
from ...models.ticket_destination_settings import TicketDestinationSettings
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    destination_id: UUID,
    *,
    body: TicketDestinationSettings,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/scan-ticket-destinations/{destination_id}".format(
            org_id=quote(str(org_id), safe=""),
            destination_id=quote(str(destination_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | TicketDestination:
    if response.status_code == 200:
        response_200 = TicketDestination.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | TicketDestination]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    destination_id: UUID,
    *,
    client: AuthenticatedClient,
    body: TicketDestinationSettings,
) -> Response[Problem | TicketDestination]:
    """Update a ticket destination

     Updating shared settings requires admission to the Scheduled scans, Investigations or Agentic QA
    private beta and a fresh browser session of an organization administrator (integration_trust).
    Shared settings include the name, description, `labels`, owner team, default flag, daily cap and
    enabled state. Changing or clearing `qa_issue.labels` or `qa_issue.routing_text` for GitHub Issues
    requires Agentic QA admission. Omit `qa_issue` to preserve the saved values or send back the
    unchanged values with any of the three admissions. Without the required admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required` and saves nothing. Reads and
    authorized deletion need no beta admission. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for the required feature.

    Args:
        org_id (UUID):
        destination_id (UUID):
        body (TicketDestinationSettings): What an administrator may change after creation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TicketDestination]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        destination_id=destination_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    destination_id: UUID,
    *,
    client: AuthenticatedClient,
    body: TicketDestinationSettings,
) -> Problem | TicketDestination | None:
    """Update a ticket destination

     Updating shared settings requires admission to the Scheduled scans, Investigations or Agentic QA
    private beta and a fresh browser session of an organization administrator (integration_trust).
    Shared settings include the name, description, `labels`, owner team, default flag, daily cap and
    enabled state. Changing or clearing `qa_issue.labels` or `qa_issue.routing_text` for GitHub Issues
    requires Agentic QA admission. Omit `qa_issue` to preserve the saved values or send back the
    unchanged values with any of the three admissions. Without the required admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required` and saves nothing. Reads and
    authorized deletion need no beta admission. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for the required feature.

    Args:
        org_id (UUID):
        destination_id (UUID):
        body (TicketDestinationSettings): What an administrator may change after creation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TicketDestination
    """

    return sync_detailed(
        org_id=org_id,
        destination_id=destination_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    destination_id: UUID,
    *,
    client: AuthenticatedClient,
    body: TicketDestinationSettings,
) -> Response[Problem | TicketDestination]:
    """Update a ticket destination

     Updating shared settings requires admission to the Scheduled scans, Investigations or Agentic QA
    private beta and a fresh browser session of an organization administrator (integration_trust).
    Shared settings include the name, description, `labels`, owner team, default flag, daily cap and
    enabled state. Changing or clearing `qa_issue.labels` or `qa_issue.routing_text` for GitHub Issues
    requires Agentic QA admission. Omit `qa_issue` to preserve the saved values or send back the
    unchanged values with any of the three admissions. Without the required admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required` and saves nothing. Reads and
    authorized deletion need no beta admission. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for the required feature.

    Args:
        org_id (UUID):
        destination_id (UUID):
        body (TicketDestinationSettings): What an administrator may change after creation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TicketDestination]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        destination_id=destination_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    destination_id: UUID,
    *,
    client: AuthenticatedClient,
    body: TicketDestinationSettings,
) -> Problem | TicketDestination | None:
    """Update a ticket destination

     Updating shared settings requires admission to the Scheduled scans, Investigations or Agentic QA
    private beta and a fresh browser session of an organization administrator (integration_trust).
    Shared settings include the name, description, `labels`, owner team, default flag, daily cap and
    enabled state. Changing or clearing `qa_issue.labels` or `qa_issue.routing_text` for GitHub Issues
    requires Agentic QA admission. Omit `qa_issue` to preserve the saved values or send back the
    unchanged values with any of the three admissions. Without the required admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required` and saves nothing. Reads and
    authorized deletion need no beta admission. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for the required feature.

    Args:
        org_id (UUID):
        destination_id (UUID):
        body (TicketDestinationSettings): What an administrator may change after creation.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TicketDestination
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            destination_id=destination_id,
            client=client,
            body=body,
        )
    ).parsed
