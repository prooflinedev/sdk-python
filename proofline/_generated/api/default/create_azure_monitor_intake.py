from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.azure_monitor_intake_issued import AzureMonitorIntakeIssued
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    connection_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/connections/{connection_id}/azure-monitor-intakes".format(
            org_id=quote(str(org_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AzureMonitorIntakeIssued | Problem:
    if response.status_code == 200:
        response_200 = AzureMonitorIntakeIssued.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AzureMonitorIntakeIssued | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AzureMonitorIntakeIssued | Problem]:
    """Issue an Azure Monitor intake

     Issue an alert webhook for a verified connection. Requires admission to the Investigations private
    beta. Without admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. Authorized callers can still list and revoke Azure Monitor intakes after
    admission ends. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Investigations. Requires a fresh browser session for an organization
    administrator (integration_trust).

    Args:
        org_id (UUID):
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AzureMonitorIntakeIssued | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AzureMonitorIntakeIssued | Problem | None:
    """Issue an Azure Monitor intake

     Issue an alert webhook for a verified connection. Requires admission to the Investigations private
    beta. Without admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. Authorized callers can still list and revoke Azure Monitor intakes after
    admission ends. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Investigations. Requires a fresh browser session for an organization
    administrator (integration_trust).

    Args:
        org_id (UUID):
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AzureMonitorIntakeIssued | Problem
    """

    return sync_detailed(
        org_id=org_id,
        connection_id=connection_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AzureMonitorIntakeIssued | Problem]:
    """Issue an Azure Monitor intake

     Issue an alert webhook for a verified connection. Requires admission to the Investigations private
    beta. Without admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. Authorized callers can still list and revoke Azure Monitor intakes after
    admission ends. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Investigations. Requires a fresh browser session for an organization
    administrator (integration_trust).

    Args:
        org_id (UUID):
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AzureMonitorIntakeIssued | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AzureMonitorIntakeIssued | Problem | None:
    """Issue an Azure Monitor intake

     Issue an alert webhook for a verified connection. Requires admission to the Investigations private
    beta. Without admission, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. Authorized callers can still list and revoke Azure Monitor intakes after
    admission ends. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Investigations. Requires a fresh browser session for an organization
    administrator (integration_trust).

    Args:
        org_id (UUID):
        connection_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AzureMonitorIntakeIssued | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            connection_id=connection_id,
            client=client,
        )
    ).parsed
