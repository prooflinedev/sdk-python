from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enterprise_link_ended import EnterpriseLinkEnded
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/enterprise-link".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnterpriseLinkEnded | Problem:
    if response.status_code == 200:
        response_200 = EnterpriseLinkEnded.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnterpriseLinkEnded | Problem]:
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
) -> Response[EnterpriseLinkEnded | Problem]:
    """End the organization's open enterprise links and invitations

     Ends all open enterprise links and declines pending enterprise invitations for the organization,
    settling any linked billing payer memberships in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an organization owner browser session (fresh
    GitLab root Owner on GitLab).

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseLinkEnded | Problem]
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
) -> EnterpriseLinkEnded | Problem | None:
    """End the organization's open enterprise links and invitations

     Ends all open enterprise links and declines pending enterprise invitations for the organization,
    settling any linked billing payer memberships in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an organization owner browser session (fresh
    GitLab root Owner on GitLab).

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseLinkEnded | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseLinkEnded | Problem]:
    """End the organization's open enterprise links and invitations

     Ends all open enterprise links and declines pending enterprise invitations for the organization,
    settling any linked billing payer memberships in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an organization owner browser session (fresh
    GitLab root Owner on GitLab).

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseLinkEnded | Problem]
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
) -> EnterpriseLinkEnded | Problem | None:
    """End the organization's open enterprise links and invitations

     Ends all open enterprise links and declines pending enterprise invitations for the organization,
    settling any linked billing payer memberships in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an organization owner browser session (fresh
    GitLab root Owner on GitLab).

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseLinkEnded | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
