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
    enterprise: UUID,
    organization_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/enterprises/{enterprise}/organizations/{organization_id}".format(
            enterprise=quote(str(enterprise), safe=""),
            organization_id=quote(str(organization_id), safe=""),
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
    enterprise: UUID,
    organization_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseLinkEnded | Problem]:
    """End an organization's enterprise link or withdraw its invitation

     Ends the selected organization's active link to this enterprise or withdraws its open invitation,
    settling any linked billing payer membership in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an enterprise administrator browser session.

    Args:
        enterprise (UUID):
        organization_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseLinkEnded | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        organization_id=organization_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    organization_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnterpriseLinkEnded | Problem | None:
    """End an organization's enterprise link or withdraw its invitation

     Ends the selected organization's active link to this enterprise or withdraws its open invitation,
    settling any linked billing payer membership in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an enterprise administrator browser session.

    Args:
        enterprise (UUID):
        organization_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseLinkEnded | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        organization_id=organization_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    organization_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseLinkEnded | Problem]:
    """End an organization's enterprise link or withdraw its invitation

     Ends the selected organization's active link to this enterprise or withdraws its open invitation,
    settling any linked billing payer membership in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an enterprise administrator browser session.

    Args:
        enterprise (UUID):
        organization_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseLinkEnded | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        organization_id=organization_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    organization_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnterpriseLinkEnded | Problem | None:
    """End an organization's enterprise link or withdraw its invitation

     Ends the selected organization's active link to this enterprise or withdraws its open invitation,
    settling any linked billing payer membership in the same transaction. Remains available even after
    Enterprise IAM private beta admission ends. Requires an enterprise administrator browser session.

    Args:
        enterprise (UUID):
        organization_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseLinkEnded | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            organization_id=organization_id,
            client=client,
        )
    ).parsed
