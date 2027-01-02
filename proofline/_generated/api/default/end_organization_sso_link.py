from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.sso_link_ended import SsoLinkEnded
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    link_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/sso/links/{link_id}".format(
            org_id=quote(str(org_id), safe=""),
            link_id=quote(str(link_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SsoLinkEnded:
    if response.status_code == 200:
        response_200 = SsoLinkEnded.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SsoLinkEnded]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | SsoLinkEnded]:
    """End a company sign-in link

     End one person's link to the organization's identity provider, with the single sign-on sessions and
    enterprise MCP tokens that came from it. The person's next company sign-in creates a new link.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SsoLinkEnded]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        link_id=link_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | SsoLinkEnded | None:
    """End a company sign-in link

     End one person's link to the organization's identity provider, with the single sign-on sessions and
    enterprise MCP tokens that came from it. The person's next company sign-in creates a new link.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SsoLinkEnded
    """

    return sync_detailed(
        org_id=org_id,
        link_id=link_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | SsoLinkEnded]:
    """End a company sign-in link

     End one person's link to the organization's identity provider, with the single sign-on sessions and
    enterprise MCP tokens that came from it. The person's next company sign-in creates a new link.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SsoLinkEnded]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        link_id=link_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    link_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | SsoLinkEnded | None:
    """End a company sign-in link

     End one person's link to the organization's identity provider, with the single sign-on sessions and
    enterprise MCP tokens that came from it. The person's next company sign-in creates a new link.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        link_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SsoLinkEnded
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            link_id=link_id,
            client=client,
        )
    ).parsed
