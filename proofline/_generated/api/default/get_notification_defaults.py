from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.notification_defaults import NotificationDefaults
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/notification-defaults".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationDefaults | Problem:
    if response.status_code == 200:
        response_200 = NotificationDefaults.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationDefaults | Problem]:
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
) -> Response[NotificationDefaults | Problem]:
    """Get the organization's inbox notification defaults

     Returns each notification kind whose inbox default an organization can set, with the organization's
    saved default (`enabled`, null when it sets none) and the catalog's default that applies then.
    Members who made no choice of their own inherit these. The response leaves out each person's email
    selections, an administrator's personal choice of how to receive the organization's weekly digest,
    and the organization's separate Slack opt-in for that digest. The opaque `revision` is also the
    strong `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationDefaults | Problem]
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
) -> NotificationDefaults | Problem | None:
    """Get the organization's inbox notification defaults

     Returns each notification kind whose inbox default an organization can set, with the organization's
    saved default (`enabled`, null when it sets none) and the catalog's default that applies then.
    Members who made no choice of their own inherit these. The response leaves out each person's email
    selections, an administrator's personal choice of how to receive the organization's weekly digest,
    and the organization's separate Slack opt-in for that digest. The opaque `revision` is also the
    strong `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationDefaults | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[NotificationDefaults | Problem]:
    """Get the organization's inbox notification defaults

     Returns each notification kind whose inbox default an organization can set, with the organization's
    saved default (`enabled`, null when it sets none) and the catalog's default that applies then.
    Members who made no choice of their own inherit these. The response leaves out each person's email
    selections, an administrator's personal choice of how to receive the organization's weekly digest,
    and the organization's separate Slack opt-in for that digest. The opaque `revision` is also the
    strong `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationDefaults | Problem]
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
) -> NotificationDefaults | Problem | None:
    """Get the organization's inbox notification defaults

     Returns each notification kind whose inbox default an organization can set, with the organization's
    saved default (`enabled`, null when it sets none) and the catalog's default that applies then.
    Members who made no choice of their own inherit these. The response leaves out each person's email
    selections, an administrator's personal choice of how to receive the organization's weekly digest,
    and the organization's separate Slack opt-in for that digest. The opaque `revision` is also the
    strong `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationDefaults | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
