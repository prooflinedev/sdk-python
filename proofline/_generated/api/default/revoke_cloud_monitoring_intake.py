from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cloud_monitoring_intake_revoked import CloudMonitoringIntakeRevoked
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    conn_id: UUID,
    intake_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/connections/gcp/{conn_id}/monitoring-intakes/{intake_id}".format(
            org_id=quote(str(org_id), safe=""),
            conn_id=quote(str(conn_id), safe=""),
            intake_id=quote(str(intake_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CloudMonitoringIntakeRevoked | Problem:
    if response.status_code == 200:
        response_200 = CloudMonitoringIntakeRevoked.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CloudMonitoringIntakeRevoked | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    conn_id: UUID,
    intake_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CloudMonitoringIntakeRevoked | Problem]:
    """Revoke a Cloud Monitoring alert intake

     Revokes a Cloud Monitoring alert intake of a Google Cloud connection. Takes a fresh browser session
    of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        conn_id (UUID):
        intake_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudMonitoringIntakeRevoked | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        intake_id=intake_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    conn_id: UUID,
    intake_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CloudMonitoringIntakeRevoked | Problem | None:
    """Revoke a Cloud Monitoring alert intake

     Revokes a Cloud Monitoring alert intake of a Google Cloud connection. Takes a fresh browser session
    of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        conn_id (UUID):
        intake_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudMonitoringIntakeRevoked | Problem
    """

    return sync_detailed(
        org_id=org_id,
        conn_id=conn_id,
        intake_id=intake_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    conn_id: UUID,
    intake_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CloudMonitoringIntakeRevoked | Problem]:
    """Revoke a Cloud Monitoring alert intake

     Revokes a Cloud Monitoring alert intake of a Google Cloud connection. Takes a fresh browser session
    of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        conn_id (UUID):
        intake_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudMonitoringIntakeRevoked | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        intake_id=intake_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    conn_id: UUID,
    intake_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CloudMonitoringIntakeRevoked | Problem | None:
    """Revoke a Cloud Monitoring alert intake

     Revokes a Cloud Monitoring alert intake of a Google Cloud connection. Takes a fresh browser session
    of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        conn_id (UUID):
        intake_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudMonitoringIntakeRevoked | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            conn_id=conn_id,
            intake_id=intake_id,
            client=client,
        )
    ).parsed
