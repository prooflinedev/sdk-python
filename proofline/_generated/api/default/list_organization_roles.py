from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.custom_organization_role_page import CustomOrganizationRolePage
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
        "url": "/v2/orgs/{org_id}/roles".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CustomOrganizationRolePage | Problem:
    if response.status_code == 200:
        response_200 = CustomOrganizationRolePage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CustomOrganizationRolePage | Problem]:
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
) -> Response[CustomOrganizationRolePage | Problem]:
    """List custom organization roles and grants

     Lists custom roles by key with their permissions and current directory grants. Grantees use GitHub
    provider identity with the recorded host. An authorized role administrator's browser session can
    read it. A bearer must have org:read, belong to a current GitHub organization owner and reach all
    repositories. Use next_cursor to continue a page or a role's grants_next_cursor to continue that
    role's grants.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): A role page's `next_cursor` or a role's `grants_next_cursor`.
        limit (int | None | Unset): Roles per catalog page, 1 to 100. Defaults to 50. A grant
            continuation returns one role.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomOrganizationRolePage | Problem]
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
) -> CustomOrganizationRolePage | Problem | None:
    """List custom organization roles and grants

     Lists custom roles by key with their permissions and current directory grants. Grantees use GitHub
    provider identity with the recorded host. An authorized role administrator's browser session can
    read it. A bearer must have org:read, belong to a current GitHub organization owner and reach all
    repositories. Use next_cursor to continue a page or a role's grants_next_cursor to continue that
    role's grants.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): A role page's `next_cursor` or a role's `grants_next_cursor`.
        limit (int | None | Unset): Roles per catalog page, 1 to 100. Defaults to 50. A grant
            continuation returns one role.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomOrganizationRolePage | Problem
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
) -> Response[CustomOrganizationRolePage | Problem]:
    """List custom organization roles and grants

     Lists custom roles by key with their permissions and current directory grants. Grantees use GitHub
    provider identity with the recorded host. An authorized role administrator's browser session can
    read it. A bearer must have org:read, belong to a current GitHub organization owner and reach all
    repositories. Use next_cursor to continue a page or a role's grants_next_cursor to continue that
    role's grants.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): A role page's `next_cursor` or a role's `grants_next_cursor`.
        limit (int | None | Unset): Roles per catalog page, 1 to 100. Defaults to 50. A grant
            continuation returns one role.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CustomOrganizationRolePage | Problem]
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
) -> CustomOrganizationRolePage | Problem | None:
    """List custom organization roles and grants

     Lists custom roles by key with their permissions and current directory grants. Grantees use GitHub
    provider identity with the recorded host. An authorized role administrator's browser session can
    read it. A bearer must have org:read, belong to a current GitHub organization owner and reach all
    repositories. Use next_cursor to continue a page or a role's grants_next_cursor to continue that
    role's grants.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): A role page's `next_cursor` or a role's `grants_next_cursor`.
        limit (int | None | Unset): Roles per catalog page, 1 to 100. Defaults to 50. A grant
            continuation returns one role.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CustomOrganizationRolePage | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            cursor=cursor,
            limit=limit,
        )
    ).parsed
