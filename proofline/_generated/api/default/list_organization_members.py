from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.organization_member_page import OrganizationMemberPage
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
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
        "url": "/v2/orgs/{org_id}/members".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> OrganizationMemberPage | Problem:
    if response.status_code == 200:
        response_200 = OrganizationMemberPage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[OrganizationMemberPage | Problem]:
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
) -> Response[OrganizationMemberPage | Problem]:
    """List organization members

     Returns the organization's active members in ascending order by lowercased display name, falling
    back to lowercased login when no display name is set. The unique Proofline user ID breaks ties in
    ascending order. Each member is keyed by provider identity, with the stored role and whether the
    person holds a developer seat. Name, login and avatar are display data. Use next_cursor to read
    current members after the saved position. If an older cursor's boundary member is no longer
    available, the API returns 400. Restart without a cursor.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): How many members to return, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationMemberPage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        limit=limit,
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
) -> OrganizationMemberPage | Problem | None:
    """List organization members

     Returns the organization's active members in ascending order by lowercased display name, falling
    back to lowercased login when no display name is set. The unique Proofline user ID breaks ties in
    ascending order. Each member is keyed by provider identity, with the stored role and whether the
    person holds a developer seat. Name, login and avatar are display data. Use next_cursor to read
    current members after the saved position. If an older cursor's boundary member is no longer
    available, the API returns 400. Restart without a cursor.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): How many members to return, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationMemberPage | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        cursor=cursor,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[OrganizationMemberPage | Problem]:
    """List organization members

     Returns the organization's active members in ascending order by lowercased display name, falling
    back to lowercased login when no display name is set. The unique Proofline user ID breaks ties in
    ascending order. Each member is keyed by provider identity, with the stored role and whether the
    person holds a developer seat. Name, login and avatar are display data. Use next_cursor to read
    current members after the saved position. If an older cursor's boundary member is no longer
    available, the API returns 400. Restart without a cursor.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): How many members to return, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationMemberPage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> OrganizationMemberPage | Problem | None:
    """List organization members

     Returns the organization's active members in ascending order by lowercased display name, falling
    back to lowercased login when no display name is set. The unique Proofline user ID breaks ties in
    ascending order. Each member is keyed by provider identity, with the stored role and whether the
    person holds a developer seat. Name, login and avatar are display data. Use next_cursor to read
    current members after the saved position. If an older cursor's boundary member is no longer
    available, the API returns 400. Restart without a cursor.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The previous page's `next_cursor`.
        limit (int | None | Unset): How many members to return, from 1 to 100. Defaults to 50.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationMemberPage | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
