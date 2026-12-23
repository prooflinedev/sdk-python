from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cloud_monitoring_intake_issued import CloudMonitoringIntakeIssued
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    conn_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/connections/gcp/{conn_id}/monitoring-intakes".format(
            org_id=quote(str(org_id), safe=""),
            conn_id=quote(str(conn_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CloudMonitoringIntakeIssued | Problem:
    if response.status_code == 200:
        response_200 = CloudMonitoringIntakeIssued.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CloudMonitoringIntakeIssued | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CloudMonitoringIntakeIssued | Problem]:
    """Issue a Cloud Monitoring alert intake

     Issues a Cloud Monitoring alert intake for a Google Cloud connection. The response carries the
    webhook credential once. Takes a fresh browser session of an organization administrator, or of a
    GitLab group Owner during setup.

    The Google Cloud read connection is generally available. Issuing an alert intake requires admission
    to the Investigations private beta. Without admission, an otherwise eligible caller receives HTTP
    403 with `private_beta_required`.

    An administrator of the organization that owns the connection can open Settings → Workspace →
    General & Notifications → Private beta. If the list is collapsed, select “Show features in private
    beta”. Then choose “Request access” next to Investigations.

    Args:
        org_id (UUID):
        conn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudMonitoringIntakeIssued | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CloudMonitoringIntakeIssued | Problem | None:
    """Issue a Cloud Monitoring alert intake

     Issues a Cloud Monitoring alert intake for a Google Cloud connection. The response carries the
    webhook credential once. Takes a fresh browser session of an organization administrator, or of a
    GitLab group Owner during setup.

    The Google Cloud read connection is generally available. Issuing an alert intake requires admission
    to the Investigations private beta. Without admission, an otherwise eligible caller receives HTTP
    403 with `private_beta_required`.

    An administrator of the organization that owns the connection can open Settings → Workspace →
    General & Notifications → Private beta. If the list is collapsed, select “Show features in private
    beta”. Then choose “Request access” next to Investigations.

    Args:
        org_id (UUID):
        conn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudMonitoringIntakeIssued | Problem
    """

    return sync_detailed(
        org_id=org_id,
        conn_id=conn_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CloudMonitoringIntakeIssued | Problem]:
    """Issue a Cloud Monitoring alert intake

     Issues a Cloud Monitoring alert intake for a Google Cloud connection. The response carries the
    webhook credential once. Takes a fresh browser session of an organization administrator, or of a
    GitLab group Owner during setup.

    The Google Cloud read connection is generally available. Issuing an alert intake requires admission
    to the Investigations private beta. Without admission, an otherwise eligible caller receives HTTP
    403 with `private_beta_required`.

    An administrator of the organization that owns the connection can open Settings → Workspace →
    General & Notifications → Private beta. If the list is collapsed, select “Show features in private
    beta”. Then choose “Request access” next to Investigations.

    Args:
        org_id (UUID):
        conn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudMonitoringIntakeIssued | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CloudMonitoringIntakeIssued | Problem | None:
    """Issue a Cloud Monitoring alert intake

     Issues a Cloud Monitoring alert intake for a Google Cloud connection. The response carries the
    webhook credential once. Takes a fresh browser session of an organization administrator, or of a
    GitLab group Owner during setup.

    The Google Cloud read connection is generally available. Issuing an alert intake requires admission
    to the Investigations private beta. Without admission, an otherwise eligible caller receives HTTP
    403 with `private_beta_required`.

    An administrator of the organization that owns the connection can open Settings → Workspace →
    General & Notifications → Private beta. If the list is collapsed, select “Show features in private
    beta”. Then choose “Request access” next to Investigations.

    Args:
        org_id (UUID):
        conn_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudMonitoringIntakeIssued | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            conn_id=conn_id,
            client=client,
        )
    ).parsed
