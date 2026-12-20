from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.gcp_connection_changed import GcpConnectionChanged
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    conn_id: UUID,
    *,
    if_unused: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["if_unused"] = if_unused

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/connections/gcp/{conn_id}".format(
            org_id=quote(str(org_id), safe=""),
            conn_id=quote(str(conn_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GcpConnectionChanged | Problem:
    if response.status_code == 200:
        response_200 = GcpConnectionChanged.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GcpConnectionChanged | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    if_unused: bool | Unset = False,
) -> Response[GcpConnectionChanged | Problem]:
    """Revoke a Google Cloud connection

     Revokes a Google Cloud connection and its Cloud Monitoring intakes. With `if_unused`, a connection
    that a configuration binds or that has an unrevoked intake is kept with 409. Takes a fresh browser
    session of an organization administrator; with `if_unused`, a GitLab group Owner's during setup too.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_unused (bool | Unset): Revoke only a connection no configuration binds and with no
            unrevoked
             Cloud Monitoring intake; any other is kept with 409. Setup
             sends it to replace an earlier attempt. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GcpConnectionChanged | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        if_unused=if_unused,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    if_unused: bool | Unset = False,
) -> GcpConnectionChanged | Problem | None:
    """Revoke a Google Cloud connection

     Revokes a Google Cloud connection and its Cloud Monitoring intakes. With `if_unused`, a connection
    that a configuration binds or that has an unrevoked intake is kept with 409. Takes a fresh browser
    session of an organization administrator; with `if_unused`, a GitLab group Owner's during setup too.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_unused (bool | Unset): Revoke only a connection no configuration binds and with no
            unrevoked
             Cloud Monitoring intake; any other is kept with 409. Setup
             sends it to replace an earlier attempt. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GcpConnectionChanged | Problem
    """

    return sync_detailed(
        org_id=org_id,
        conn_id=conn_id,
        client=client,
        if_unused=if_unused,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    if_unused: bool | Unset = False,
) -> Response[GcpConnectionChanged | Problem]:
    """Revoke a Google Cloud connection

     Revokes a Google Cloud connection and its Cloud Monitoring intakes. With `if_unused`, a connection
    that a configuration binds or that has an unrevoked intake is kept with 409. Takes a fresh browser
    session of an organization administrator; with `if_unused`, a GitLab group Owner's during setup too.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_unused (bool | Unset): Revoke only a connection no configuration binds and with no
            unrevoked
             Cloud Monitoring intake; any other is kept with 409. Setup
             sends it to replace an earlier attempt. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GcpConnectionChanged | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        if_unused=if_unused,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    if_unused: bool | Unset = False,
) -> GcpConnectionChanged | Problem | None:
    """Revoke a Google Cloud connection

     Revokes a Google Cloud connection and its Cloud Monitoring intakes. With `if_unused`, a connection
    that a configuration binds or that has an unrevoked intake is kept with 409. Takes a fresh browser
    session of an organization administrator; with `if_unused`, a GitLab group Owner's during setup too.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_unused (bool | Unset): Revoke only a connection no configuration binds and with no
            unrevoked
             Cloud Monitoring intake; any other is kept with 409. Setup
             sends it to replace an earlier attempt. Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GcpConnectionChanged | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            conn_id=conn_id,
            client=client,
            if_unused=if_unused,
        )
    ).parsed
