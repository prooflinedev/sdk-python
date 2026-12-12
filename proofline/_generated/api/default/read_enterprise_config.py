from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enterprise_configuration import EnterpriseConfiguration
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    enterprise: UUID,
    *,
    explain: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["explain"] = explain

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/enterprises/{enterprise}/config".format(
            enterprise=quote(str(enterprise), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnterpriseConfiguration | Problem:
    if response.status_code == 200:
        response_200 = EnterpriseConfiguration.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnterpriseConfiguration | Problem]:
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
    explain: bool | Unset = False,
) -> Response[EnterpriseConfiguration | Problem]:
    """Read enterprise configuration

     Returns the enterprise's saved overrides and effective settings. With `explain=true`, also returns
    per-setting sources and lock owners. An enterprise administrator's session or an enterprise read
    grant for this enterprise can call it. An absent enterprise or one outside the caller's authority
    returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        explain (bool | Unset): Include the source of each effective setting and the owner of any
            lock. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseConfiguration | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        explain=explain,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    explain: bool | Unset = False,
) -> EnterpriseConfiguration | Problem | None:
    """Read enterprise configuration

     Returns the enterprise's saved overrides and effective settings. With `explain=true`, also returns
    per-setting sources and lock owners. An enterprise administrator's session or an enterprise read
    grant for this enterprise can call it. An absent enterprise or one outside the caller's authority
    returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        explain (bool | Unset): Include the source of each effective setting and the owner of any
            lock. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseConfiguration | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        client=client,
        explain=explain,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    explain: bool | Unset = False,
) -> Response[EnterpriseConfiguration | Problem]:
    """Read enterprise configuration

     Returns the enterprise's saved overrides and effective settings. With `explain=true`, also returns
    per-setting sources and lock owners. An enterprise administrator's session or an enterprise read
    grant for this enterprise can call it. An absent enterprise or one outside the caller's authority
    returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        explain (bool | Unset): Include the source of each effective setting and the owner of any
            lock. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseConfiguration | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        explain=explain,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    explain: bool | Unset = False,
) -> EnterpriseConfiguration | Problem | None:
    """Read enterprise configuration

     Returns the enterprise's saved overrides and effective settings. With `explain=true`, also returns
    per-setting sources and lock owners. An enterprise administrator's session or an enterprise read
    grant for this enterprise can call it. An absent enterprise or one outside the caller's authority
    returns `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        explain (bool | Unset): Include the source of each effective setting and the owner of any
            lock. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseConfiguration | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            client=client,
            explain=explain,
        )
    ).parsed
