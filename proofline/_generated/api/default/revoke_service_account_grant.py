from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.service_account_grant_revoked import ServiceAccountGrantRevoked
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    service_account_id: UUID,
    grant_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/service-accounts/{service_account_id}/repository-grants/{grant_id}".format(
            org_id=quote(str(org_id), safe=""),
            service_account_id=quote(str(service_account_id), safe=""),
            grant_id=quote(str(grant_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ServiceAccountGrantRevoked:
    if response.status_code == 200:
        response_200 = ServiceAccountGrantRevoked.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ServiceAccountGrantRevoked]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    service_account_id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ServiceAccountGrantRevoked]:
    """Revoke a service account repository grant

     Only a customer organization administrator with a fresh browser session can make this change.

    Args:
        org_id (UUID):
        service_account_id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ServiceAccountGrantRevoked]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        grant_id=grant_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    service_account_id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ServiceAccountGrantRevoked | None:
    """Revoke a service account repository grant

     Only a customer organization administrator with a fresh browser session can make this change.

    Args:
        org_id (UUID):
        service_account_id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ServiceAccountGrantRevoked
    """

    return sync_detailed(
        org_id=org_id,
        service_account_id=service_account_id,
        grant_id=grant_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    service_account_id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ServiceAccountGrantRevoked]:
    """Revoke a service account repository grant

     Only a customer organization administrator with a fresh browser session can make this change.

    Args:
        org_id (UUID):
        service_account_id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ServiceAccountGrantRevoked]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        grant_id=grant_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    service_account_id: UUID,
    grant_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ServiceAccountGrantRevoked | None:
    """Revoke a service account repository grant

     Only a customer organization administrator with a fresh browser session can make this change.

    Args:
        org_id (UUID):
        service_account_id (UUID):
        grant_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ServiceAccountGrantRevoked
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            service_account_id=service_account_id,
            grant_id=grant_id,
            client=client,
        )
    ).parsed
