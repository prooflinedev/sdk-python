from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.repository_list_page import RepositoryListPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    reviewed: bool | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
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

    json_reviewed: bool | None | Unset
    if isinstance(reviewed, Unset):
        json_reviewed = UNSET
    else:
        json_reviewed = reviewed
    params["reviewed"] = json_reviewed

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/repos".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RepositoryListPage:
    if response.status_code == 200:
        response_200 = RepositoryListPage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RepositoryListPage]:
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
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    reviewed: bool | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Response[Problem | RepositoryListPage]:
    """List repositories and their review settings

     Lists linked repositories visible to the caller in ascending repository ID order. Filter by
    effective review state or a case-insensitive substring of the full name. Follow next_cursor with the
    same filters until it is null, including after a short or empty page.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continuation returned by the preceding page with the same
            filters.
        limit (int | None | Unset): Maximum items to return, from 1 to 100. Defaults to 50.
        reviewed (bool | None | Unset): Include repositories with this effective review-enabled
            value.
        search (None | str | Unset): Case-insensitive literal substring of the repository's full
            name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryListPage]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        limit=limit,
        reviewed=reviewed,
        search=search,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    reviewed: bool | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Problem | RepositoryListPage | None:
    """List repositories and their review settings

     Lists linked repositories visible to the caller in ascending repository ID order. Filter by
    effective review state or a case-insensitive substring of the full name. Follow next_cursor with the
    same filters until it is null, including after a short or empty page.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continuation returned by the preceding page with the same
            filters.
        limit (int | None | Unset): Maximum items to return, from 1 to 100. Defaults to 50.
        reviewed (bool | None | Unset): Include repositories with this effective review-enabled
            value.
        search (None | str | Unset): Case-insensitive literal substring of the repository's full
            name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryListPage
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        cursor=cursor,
        limit=limit,
        reviewed=reviewed,
        search=search,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    reviewed: bool | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Response[Problem | RepositoryListPage]:
    """List repositories and their review settings

     Lists linked repositories visible to the caller in ascending repository ID order. Filter by
    effective review state or a case-insensitive substring of the full name. Follow next_cursor with the
    same filters until it is null, including after a short or empty page.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continuation returned by the preceding page with the same
            filters.
        limit (int | None | Unset): Maximum items to return, from 1 to 100. Defaults to 50.
        reviewed (bool | None | Unset): Include repositories with this effective review-enabled
            value.
        search (None | str | Unset): Case-insensitive literal substring of the repository's full
            name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryListPage]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        limit=limit,
        reviewed=reviewed,
        search=search,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    reviewed: bool | None | Unset = UNSET,
    search: None | str | Unset = UNSET,
) -> Problem | RepositoryListPage | None:
    """List repositories and their review settings

     Lists linked repositories visible to the caller in ascending repository ID order. Filter by
    effective review state or a case-insensitive substring of the full name. Follow next_cursor with the
    same filters until it is null, including after a short or empty page.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continuation returned by the preceding page with the same
            filters.
        limit (int | None | Unset): Maximum items to return, from 1 to 100. Defaults to 50.
        reviewed (bool | None | Unset): Include repositories with this effective review-enabled
            value.
        search (None | str | Unset): Case-insensitive literal substring of the repository's full
            name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryListPage
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            cursor=cursor,
            limit=limit,
            reviewed=reviewed,
            search=search,
        )
    ).parsed
