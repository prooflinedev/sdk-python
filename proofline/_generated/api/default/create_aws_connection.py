from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.aws_connection_view import AwsConnectionView
from ...models.create_aws_request import CreateAwsRequest
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    body: CreateAwsRequest | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/connections/aws".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AwsConnectionView | Problem:
    if response.status_code == 200:
        response_200 = AwsConnectionView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AwsConnectionView | Problem]:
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
    body: CreateAwsRequest | Unset = UNSET,
) -> Response[AwsConnectionView | Problem]:
    """Start or resume an AWS connection

     Supply a 12-digit aws_account_id and at least one region. Returns id, external_id and role_name for
    that account. Requires an organization-wide setup:write approval and cloud:connect. A fresh
    administrator browser session can also start an unnamed connection.

    Args:
        org_id (UUID):
        body (CreateAwsRequest | Unset): What a new connection's role leaves out. Without a body,
            a new connection
             reads everything the manifest grants, and a resumed one keeps its choice.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsConnectionView | Problem]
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
    body: CreateAwsRequest | Unset = UNSET,
) -> AwsConnectionView | Problem | None:
    """Start or resume an AWS connection

     Supply a 12-digit aws_account_id and at least one region. Returns id, external_id and role_name for
    that account. Requires an organization-wide setup:write approval and cloud:connect. A fresh
    administrator browser session can also start an unnamed connection.

    Args:
        org_id (UUID):
        body (CreateAwsRequest | Unset): What a new connection's role leaves out. Without a body,
            a new connection
             reads everything the manifest grants, and a resumed one keeps its choice.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsConnectionView | Problem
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
    body: CreateAwsRequest | Unset = UNSET,
) -> Response[AwsConnectionView | Problem]:
    """Start or resume an AWS connection

     Supply a 12-digit aws_account_id and at least one region. Returns id, external_id and role_name for
    that account. Requires an organization-wide setup:write approval and cloud:connect. A fresh
    administrator browser session can also start an unnamed connection.

    Args:
        org_id (UUID):
        body (CreateAwsRequest | Unset): What a new connection's role leaves out. Without a body,
            a new connection
             reads everything the manifest grants, and a resumed one keeps its choice.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsConnectionView | Problem]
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
    body: CreateAwsRequest | Unset = UNSET,
) -> AwsConnectionView | Problem | None:
    """Start or resume an AWS connection

     Supply a 12-digit aws_account_id and at least one region. Returns id, external_id and role_name for
    that account. Requires an organization-wide setup:write approval and cloud:connect. A fresh
    administrator browser session can also start an unnamed connection.

    Args:
        org_id (UUID):
        body (CreateAwsRequest | Unset): What a new connection's role leaves out. Without a body,
            a new connection
             reads everything the manifest grants, and a resumed one keeps its choice.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsConnectionView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
