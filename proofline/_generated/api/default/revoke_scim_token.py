from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.scim_token_revoked import ScimTokenRevoked
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    token_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/scim/tokens/{token_id}".format(
            org_id=quote(str(org_id), safe=""),
            token_id=quote(str(token_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ScimTokenRevoked:
    if response.status_code == 200:
        response_200 = ScimTokenRevoked.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ScimTokenRevoked]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ScimTokenRevoked]:
    """Revoke a SCIM provisioning token

     Revoke an organization's SCIM token so the identity provider can no longer authenticate with it.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ScimTokenRevoked]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        token_id=token_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ScimTokenRevoked | None:
    """Revoke a SCIM provisioning token

     Revoke an organization's SCIM token so the identity provider can no longer authenticate with it.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ScimTokenRevoked
    """

    return sync_detailed(
        org_id=org_id,
        token_id=token_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ScimTokenRevoked]:
    """Revoke a SCIM provisioning token

     Revoke an organization's SCIM token so the identity provider can no longer authenticate with it.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ScimTokenRevoked]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        token_id=token_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    token_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ScimTokenRevoked | None:
    """Revoke a SCIM provisioning token

     Revoke an organization's SCIM token so the identity provider can no longer authenticate with it.
    Requires a fresh full browser session for an organization owner.

    Args:
        org_id (UUID):
        token_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ScimTokenRevoked
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            token_id=token_id,
            client=client,
        )
    ).parsed
