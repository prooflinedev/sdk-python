from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enterprise_organization_page import EnterpriseOrganizationPage
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    enterprise_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v2/enterprises/{enterprise_id}/organizations".format(
            enterprise_id=quote(str(enterprise_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnterpriseOrganizationPage | Problem:
    if response.status_code == 200:
        response_200 = EnterpriseOrganizationPage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnterpriseOrganizationPage | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[EnterpriseOrganizationPage | Problem]:
    """List enterprise organizations

     Lists the enterprise's organizations: each organization whose owner accepted a standing link, with
    its source provider, host and namespace, and each open invitation, which names only the
    organization. An ended link and a deleted organization are not listed. Ordered by `organization_id`,
    with cursor pagination. An enterprise administrator's session or an enterprise read grant for this
    enterprise can call it.

    Args:
        enterprise_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the previous page.
        limit (int | None | Unset): 1 to 100 organizations; 50 when absent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseOrganizationPage | Problem]
    """

    kwargs = _get_kwargs(
        enterprise_id=enterprise_id,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> EnterpriseOrganizationPage | Problem | None:
    """List enterprise organizations

     Lists the enterprise's organizations: each organization whose owner accepted a standing link, with
    its source provider, host and namespace, and each open invitation, which names only the
    organization. An ended link and a deleted organization are not listed. Ordered by `organization_id`,
    with cursor pagination. An enterprise administrator's session or an enterprise read grant for this
    enterprise can call it.

    Args:
        enterprise_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the previous page.
        limit (int | None | Unset): 1 to 100 organizations; 50 when absent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseOrganizationPage | Problem
    """

    return sync_detailed(
        enterprise_id=enterprise_id,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    enterprise_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[EnterpriseOrganizationPage | Problem]:
    """List enterprise organizations

     Lists the enterprise's organizations: each organization whose owner accepted a standing link, with
    its source provider, host and namespace, and each open invitation, which names only the
    organization. An ended link and a deleted organization are not listed. Ordered by `organization_id`,
    with cursor pagination. An enterprise administrator's session or an enterprise read grant for this
    enterprise can call it.

    Args:
        enterprise_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the previous page.
        limit (int | None | Unset): 1 to 100 organizations; 50 when absent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseOrganizationPage | Problem]
    """

    kwargs = _get_kwargs(
        enterprise_id=enterprise_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> EnterpriseOrganizationPage | Problem | None:
    """List enterprise organizations

     Lists the enterprise's organizations: each organization whose owner accepted a standing link, with
    its source provider, host and namespace, and each open invitation, which names only the
    organization. An ended link and a deleted organization are not listed. Ordered by `organization_id`,
    with cursor pagination. An enterprise administrator's session or an enterprise read grant for this
    enterprise can call it.

    Args:
        enterprise_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the previous page.
        limit (int | None | Unset): 1 to 100 organizations; 50 when absent.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseOrganizationPage | Problem
    """

    return (
        await asyncio_detailed(
            enterprise_id=enterprise_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
