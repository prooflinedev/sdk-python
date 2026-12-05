from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enterprise_rule import EnterpriseRule
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    enterprise: UUID,
    name: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/enterprises/{enterprise}/rules/{name}".format(
            enterprise=quote(str(enterprise), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnterpriseRule | Problem:
    if response.status_code == 200:
        response_200 = EnterpriseRule.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnterpriseRule | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseRule | Problem]:
    """Read an enterprise rule

     Returns the latest saved revision of a named rule and its strong ETag. An enterprise administrator's
    session or an enterprise read grant for this enterprise can call it. An absent rule or an enterprise
    outside the caller's authority returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseRule | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        name=name,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> EnterpriseRule | Problem | None:
    """Read an enterprise rule

     Returns the latest saved revision of a named rule and its strong ETag. An enterprise administrator's
    session or an enterprise read grant for this enterprise can call it. An absent rule or an enterprise
    outside the caller's authority returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseRule | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        name=name,
        client=client,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseRule | Problem]:
    """Read an enterprise rule

     Returns the latest saved revision of a named rule and its strong ETag. An enterprise administrator's
    session or an enterprise read grant for this enterprise can call it. An absent rule or an enterprise
    outside the caller's authority returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseRule | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        name=name,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
) -> EnterpriseRule | Problem | None:
    """Read an enterprise rule

     Returns the latest saved revision of a named rule and its strong ETag. An enterprise administrator's
    session or an enterprise read grant for this enterprise can call it. An absent rule or an enterprise
    outside the caller's authority returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        name (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseRule | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            name=name,
            client=client,
        )
    ).parsed
