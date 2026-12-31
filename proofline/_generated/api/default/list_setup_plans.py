from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.setup_plan_list import SetupPlanList
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    before: None | Unset | UUID = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_before: None | str | Unset
    if isinstance(before, Unset):
        json_before = UNSET
    elif isinstance(before, UUID):
        json_before = str(before)
    else:
        json_before = before
    params["before"] = json_before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/setup/plans".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupPlanList:
    if response.status_code == 200:
        response_200 = SetupPlanList.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupPlanList]:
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
    before: None | Unset | UUID = UNSET,
) -> Response[Problem | SetupPlanList]:
    """List your setup plans

     Returns up to 20 plans in descending ID order. Pass next_before as before until next_before is null.
    Requires an administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        before (None | Unset | UUID): Return the next page after this plan ID in descending ID
            order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupPlanList]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    before: None | Unset | UUID = UNSET,
) -> Problem | SetupPlanList | None:
    """List your setup plans

     Returns up to 20 plans in descending ID order. Pass next_before as before until next_before is null.
    Requires an administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        before (None | Unset | UUID): Return the next page after this plan ID in descending ID
            order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupPlanList
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        before=before,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    before: None | Unset | UUID = UNSET,
) -> Response[Problem | SetupPlanList]:
    """List your setup plans

     Returns up to 20 plans in descending ID order. Pass next_before as before until next_before is null.
    Requires an administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        before (None | Unset | UUID): Return the next page after this plan ID in descending ID
            order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupPlanList]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    before: None | Unset | UUID = UNSET,
) -> Problem | SetupPlanList | None:
    """List your setup plans

     Returns up to 20 plans in descending ID order. Pass next_before as before until next_before is null.
    Requires an administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        before (None | Unset | UUID): Return the next page after this plan ID in descending ID
            order.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupPlanList
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            before=before,
        )
    ).parsed
