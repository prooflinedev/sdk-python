from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.notification_google_status import NotificationGoogleStatus
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/me/orgs/{org_id}/notification-google-link".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationGoogleStatus | Problem:
    if response.status_code == 200:
        response_200 = NotificationGoogleStatus.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationGoogleStatus | Problem]:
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
) -> Response[NotificationGoogleStatus | Problem]:
    """Unlink your Google account

     Removes the signed-in person's Google account link in this organization and returns the person's
    link state. Repeating the request when no account is linked succeeds and returns the same state.
    Requires a browser session of an organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationGoogleStatus | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> NotificationGoogleStatus | Problem | None:
    """Unlink your Google account

     Removes the signed-in person's Google account link in this organization and returns the person's
    link state. Repeating the request when no account is linked succeeds and returns the same state.
    Requires a browser session of an organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationGoogleStatus | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[NotificationGoogleStatus | Problem]:
    """Unlink your Google account

     Removes the signed-in person's Google account link in this organization and returns the person's
    link state. Repeating the request when no account is linked succeeds and returns the same state.
    Requires a browser session of an organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationGoogleStatus | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> NotificationGoogleStatus | Problem | None:
    """Unlink your Google account

     Removes the signed-in person's Google account link in this organization and returns the person's
    link state. Repeating the request when no account is linked succeeds and returns the same state.
    Requires a browser session of an organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationGoogleStatus | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
