from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.organization_billing import OrganizationBilling
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/billing".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> OrganizationBilling | Problem:
    if response.status_code == 200:
        response_200 = OrganizationBilling.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[OrganizationBilling | Problem]:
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
) -> Response[OrganizationBilling | Problem]:
    """Get the organization's spending this month

     Returns the credits the organization has used since the start of the current UTC calendar month, in
    microcredits, and its own `monthly_credit_limit` in credits, which is null when it has none. Spend
    counts every charge to the organization, as its monthly limit does. Repository and team limits are
    not reported. A token restricted to some repositories is refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationBilling | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> OrganizationBilling | Problem | None:
    """Get the organization's spending this month

     Returns the credits the organization has used since the start of the current UTC calendar month, in
    microcredits, and its own `monthly_credit_limit` in credits, which is null when it has none. Spend
    counts every charge to the organization, as its monthly limit does. Repository and team limits are
    not reported. A token restricted to some repositories is refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationBilling | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[OrganizationBilling | Problem]:
    """Get the organization's spending this month

     Returns the credits the organization has used since the start of the current UTC calendar month, in
    microcredits, and its own `monthly_credit_limit` in credits, which is null when it has none. Spend
    counts every charge to the organization, as its monthly limit does. Repository and team limits are
    not reported. A token restricted to some repositories is refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OrganizationBilling | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> OrganizationBilling | Problem | None:
    """Get the organization's spending this month

     Returns the credits the organization has used since the start of the current UTC calendar month, in
    microcredits, and its own `monthly_credit_limit` in credits, which is null when it has none. Spend
    counts every charge to the organization, as its monthly limit does. Repository and team limits are
    not reported. A token restricted to some repositories is refused.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OrganizationBilling | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
