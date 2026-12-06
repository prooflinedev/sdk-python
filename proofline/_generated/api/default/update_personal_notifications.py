from http import HTTPStatus
from typing import Any

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.personal_notifications import PersonalNotifications
from ...models.personal_notifications_update import PersonalNotificationsUpdate
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    *,
    body: PersonalNotificationsUpdate,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/me/notifications",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PersonalNotifications | Problem:
    if response.status_code == 200:
        response_200 = PersonalNotifications.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PersonalNotifications | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationsUpdate,
    if_match: str,
) -> Response[PersonalNotifications | Problem]:
    """Change your product news choice

     Echo the displayed wording version and the ETag from your read. Only the signed-in person may
    consent. A withdrawal remains available if delivery stops.

    Args:
        if_match (str):
        body (PersonalNotificationsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalNotifications | Problem]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationsUpdate,
    if_match: str,
) -> PersonalNotifications | Problem | None:
    """Change your product news choice

     Echo the displayed wording version and the ETag from your read. Only the signed-in person may
    consent. A withdrawal remains available if delivery stops.

    Args:
        if_match (str):
        body (PersonalNotificationsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalNotifications | Problem
    """

    return sync_detailed(
        client=client,
        body=body,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationsUpdate,
    if_match: str,
) -> Response[PersonalNotifications | Problem]:
    """Change your product news choice

     Echo the displayed wording version and the ETag from your read. Only the signed-in person may
    consent. A withdrawal remains available if delivery stops.

    Args:
        if_match (str):
        body (PersonalNotificationsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalNotifications | Problem]
    """

    kwargs = _get_kwargs(
        body=body,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationsUpdate,
    if_match: str,
) -> PersonalNotifications | Problem | None:
    """Change your product news choice

     Echo the displayed wording version and the ETag from your read. Only the signed-in person may
    consent. A withdrawal remains available if delivery stops.

    Args:
        if_match (str):
        body (PersonalNotificationsUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalNotifications | Problem
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            if_match=if_match,
        )
    ).parsed
