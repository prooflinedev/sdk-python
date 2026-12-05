from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enterprise_rule_page import EnterpriseRulePage
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    enterprise: UUID,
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
        "url": "/v2/enterprises/{enterprise}/rules".format(
            enterprise=quote(str(enterprise), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnterpriseRulePage | Problem:
    if response.status_code == 200:
        response_200 = EnterpriseRulePage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnterpriseRulePage | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[EnterpriseRulePage | Problem]:
    """List enterprise rules

     Returns the latest saved revision of each rule, ordered by unique rule name, with cursor pagination.
    An enterprise administrator's session or an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): Rules per page, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseRulePage | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        cursor=cursor,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> EnterpriseRulePage | Problem | None:
    """List enterprise rules

     Returns the latest saved revision of each rule, ordered by unique rule name, with cursor pagination.
    An enterprise administrator's session or an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): Rules per page, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseRulePage | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[EnterpriseRulePage | Problem]:
    """List enterprise rules

     Returns the latest saved revision of each rule, ordered by unique rule name, with cursor pagination.
    An enterprise administrator's session or an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): Rules per page, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseRulePage | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> EnterpriseRulePage | Problem | None:
    """List enterprise rules

     Returns the latest saved revision of each rule, ordered by unique rule name, with cursor pagination.
    An enterprise administrator's session or an enterprise read grant for this enterprise can call it.

    Args:
        enterprise (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): Rules per page, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseRulePage | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
