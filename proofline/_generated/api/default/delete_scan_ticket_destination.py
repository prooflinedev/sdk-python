from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.deleted_scan_ticket_destination import DeletedScanTicketDestination
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    destination_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/scan-ticket-destinations/{destination_id}".format(
            org_id=quote(str(org_id), safe=""),
            destination_id=quote(str(destination_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeletedScanTicketDestination | Problem:
    if response.status_code == 200:
        response_200 = DeletedScanTicketDestination.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeletedScanTicketDestination | Problem]:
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
) -> Response[DeletedScanTicketDestination | Problem]:
    """Delete a ticket destination

     Deletes a ticket destination of the organization. Requires a fresh browser session of an
    organization administrator (integration_trust); API tokens and setup tokens are refused. Deletion
    needs no beta admission.

    Args:
        org_id (UUID):
        destination_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedScanTicketDestination | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        destination_id=destination_id,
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
) -> DeletedScanTicketDestination | Problem | None:
    """Delete a ticket destination

     Deletes a ticket destination of the organization. Requires a fresh browser session of an
    organization administrator (integration_trust); API tokens and setup tokens are refused. Deletion
    needs no beta admission.

    Args:
        org_id (UUID):
        destination_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedScanTicketDestination | Problem
    """

    return sync_detailed(
        org_id=org_id,
        destination_id=destination_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    destination_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[DeletedScanTicketDestination | Problem]:
    """Delete a ticket destination

     Deletes a ticket destination of the organization. Requires a fresh browser session of an
    organization administrator (integration_trust); API tokens and setup tokens are refused. Deletion
    needs no beta admission.

    Args:
        org_id (UUID):
        destination_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedScanTicketDestination | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        destination_id=destination_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    destination_id: UUID,
    *,
    client: AuthenticatedClient,
) -> DeletedScanTicketDestination | Problem | None:
    """Delete a ticket destination

     Deletes a ticket destination of the organization. Requires a fresh browser session of an
    organization administrator (integration_trust); API tokens and setup tokens are refused. Deletion
    needs no beta admission.

    Args:
        org_id (UUID):
        destination_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedScanTicketDestination | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            destination_id=destination_id,
            client=client,
        )
    ).parsed
