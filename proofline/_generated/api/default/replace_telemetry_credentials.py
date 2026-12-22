from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.telemetry_credentials import TelemetryCredentials
from ...models.telemetry_credentials_stored import TelemetryCredentialsStored
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    connection_id: UUID,
    *,
    body: TelemetryCredentials,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/telemetry-connections/{connection_id}/credentials".format(
            org_id=quote(str(org_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | TelemetryCredentialsStored:
    if response.status_code == 200:
        response_200 = TelemetryCredentialsStored.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | TelemetryCredentialsStored]:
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
    body: TelemetryCredentials,
) -> Response[Problem | TelemetryCredentialsStored]:
    """Replace a telemetry provider's write-only credentials

     Only an organization administrator with a fresh browser session can make this change. Replacing
    credentials requires access to the Investigations private beta unless the connection still signs
    webhooks. The connection must be active and the new token must read the same Sentry organization. If
    you rotate credentials without beta access and the credential reference changes during replacement,
    the API returns HTTP 409 Conflict. Retry the replacement.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        connection_id (UUID):
        body (TelemetryCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TelemetryCredentialsStored]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        body=body,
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
    body: TelemetryCredentials,
) -> Problem | TelemetryCredentialsStored | None:
    """Replace a telemetry provider's write-only credentials

     Only an organization administrator with a fresh browser session can make this change. Replacing
    credentials requires access to the Investigations private beta unless the connection still signs
    webhooks. The connection must be active and the new token must read the same Sentry organization. If
    you rotate credentials without beta access and the credential reference changes during replacement,
    the API returns HTTP 409 Conflict. Retry the replacement.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        connection_id (UUID):
        body (TelemetryCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TelemetryCredentialsStored
    """

    return sync_detailed(
        org_id=org_id,
        connection_id=connection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: TelemetryCredentials,
) -> Response[Problem | TelemetryCredentialsStored]:
    """Replace a telemetry provider's write-only credentials

     Only an organization administrator with a fresh browser session can make this change. Replacing
    credentials requires access to the Investigations private beta unless the connection still signs
    webhooks. The connection must be active and the new token must read the same Sentry organization. If
    you rotate credentials without beta access and the credential reference changes during replacement,
    the API returns HTTP 409 Conflict. Retry the replacement.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        connection_id (UUID):
        body (TelemetryCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | TelemetryCredentialsStored]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: TelemetryCredentials,
) -> Problem | TelemetryCredentialsStored | None:
    """Replace a telemetry provider's write-only credentials

     Only an organization administrator with a fresh browser session can make this change. Replacing
    credentials requires access to the Investigations private beta unless the connection still signs
    webhooks. The connection must be active and the new token must read the same Sentry organization. If
    you rotate credentials without beta access and the credential reference changes during replacement,
    the API returns HTTP 409 Conflict. Retry the replacement.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        connection_id (UUID):
        body (TelemetryCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | TelemetryCredentialsStored
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            connection_id=connection_id,
            client=client,
            body=body,
        )
    ).parsed
