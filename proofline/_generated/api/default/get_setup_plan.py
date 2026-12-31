from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.setup_plan import SetupPlan
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    plan_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/setup/plans/{plan_id}".format(
            org_id=quote(str(org_id), safe=""),
            plan_id=quote(str(plan_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupPlan:
    if response.status_code == 200:
        response_200 = SetupPlan.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupPlan]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | SetupPlan]:
    """Read a setup plan

     Returns your plan, its current state and the text to show the person. Requires an administrator’s
    setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupPlan]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        plan_id=plan_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | SetupPlan | None:
    """Read a setup plan

     Returns your plan, its current state and the text to show the person. Requires an administrator’s
    setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupPlan
    """

    return sync_detailed(
        org_id=org_id,
        plan_id=plan_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | SetupPlan]:
    """Read a setup plan

     Returns your plan, its current state and the text to show the person. Requires an administrator’s
    setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupPlan]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        plan_id=plan_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    plan_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | SetupPlan | None:
    """Read a setup plan

     Returns your plan, its current state and the text to show the person. Requires an administrator’s
    setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupPlan
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            plan_id=plan_id,
            client=client,
        )
    ).parsed
