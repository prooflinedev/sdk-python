from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.notification_google_consent import NotificationGoogleConsent
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/me/orgs/{org_id}/notification-google-link".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationGoogleConsent | Problem:
    if response.status_code == 200:
        response_200 = NotificationGoogleConsent.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationGoogleConsent | Problem]:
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
) -> Response[NotificationGoogleConsent | Problem]:
    """Start linking your Google account

     Returns the Google consent URL that links the signed-in person's Google account in this
    organization. The consent is bound to the person, the organization and the browser session that
    started it, expires after 10 minutes and completes once, in that same session. Completing it
    replaces the person's earlier link in the organization. Requires a browser session of an
    organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationGoogleConsent | Problem]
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
) -> NotificationGoogleConsent | Problem | None:
    """Start linking your Google account

     Returns the Google consent URL that links the signed-in person's Google account in this
    organization. The consent is bound to the person, the organization and the browser session that
    started it, expires after 10 minutes and completes once, in that same session. Completing it
    replaces the person's earlier link in the organization. Requires a browser session of an
    organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationGoogleConsent | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[NotificationGoogleConsent | Problem]:
    """Start linking your Google account

     Returns the Google consent URL that links the signed-in person's Google account in this
    organization. The consent is bound to the person, the organization and the browser session that
    started it, expires after 10 minutes and completes once, in that same session. Completing it
    replaces the person's earlier link in the organization. Requires a browser session of an
    organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationGoogleConsent | Problem]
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
) -> NotificationGoogleConsent | Problem | None:
    """Start linking your Google account

     Returns the Google consent URL that links the signed-in person's Google account in this
    organization. The consent is bound to the person, the organization and the browser session that
    started it, expires after 10 minutes and completes once, in that same session. Completing it
    replaces the person's earlier link in the organization. Requires a browser session of an
    organization member; API tokens are refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationGoogleConsent | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
