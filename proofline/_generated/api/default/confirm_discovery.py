from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.confirm_request import ConfirmRequest
from ...models.confirm_response import ConfirmResponse
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: ConfirmRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/discovery/confirm".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfirmResponse | Problem:
    if response.status_code == 200:
        response_200 = ConfirmResponse.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConfirmResponse | Problem]:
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
    body: ConfirmRequest,
) -> Response[ConfirmResponse | Problem]:
    """Confirm discovered environment groupings

     Creates or extends environments from confirmed discovery groupings and records the
    discovery_confirmed milestone. Takes a fresh browser session of an organization administrator.

    Args:
        org_id (UUID):
        body (ConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfirmRequest,
) -> ConfirmResponse | Problem | None:
    """Confirm discovered environment groupings

     Creates or extends environments from confirmed discovery groupings and records the
    discovery_confirmed milestone. Takes a fresh browser session of an organization administrator.

    Args:
        org_id (UUID):
        body (ConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmResponse | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfirmRequest,
) -> Response[ConfirmResponse | Problem]:
    """Confirm discovered environment groupings

     Creates or extends environments from confirmed discovery groupings and records the
    discovery_confirmed milestone. Takes a fresh browser session of an organization administrator.

    Args:
        org_id (UUID):
        body (ConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfirmResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfirmRequest,
) -> ConfirmResponse | Problem | None:
    """Confirm discovered environment groupings

     Creates or extends environments from confirmed discovery groupings and records the
    discovery_confirmed milestone. Takes a fresh browser session of an organization administrator.

    Args:
        org_id (UUID):
        body (ConfirmRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfirmResponse | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
