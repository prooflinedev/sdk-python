from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.aws_inventory_repair_change import AwsInventoryRepairChange
from ...models.open_aws_inventory_repair_change import OpenAwsInventoryRepairChange
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    conn_id: UUID,
    *,
    body: OpenAwsInventoryRepairChange,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/integrations/aws/{conn_id}/inventory-repair/changes".format(
            org_id=quote(str(org_id), safe=""),
            conn_id=quote(str(conn_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AwsInventoryRepairChange | Problem:
    if response.status_code == 200:
        response_200 = AwsInventoryRepairChange.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AwsInventoryRepairChange | Problem]:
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
    body: OpenAwsInventoryRepairChange,
) -> Response[AwsInventoryRepairChange | Problem]:
    """Open a draft change with an AWS connection's repair policy

     Opens a draft pull request or merge request that adds the Terraform policy for the connection's
    refused reads to one `.tf` file in a connected repository. Repeating the request for the same file
    and policy returns the change that is already there. Takes a fresh browser session of an
    organization administrator.

    Args:
        org_id (UUID):
        conn_id (UUID):
        body (OpenAwsInventoryRepairChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsInventoryRepairChange | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        body=body,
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
    body: OpenAwsInventoryRepairChange,
) -> AwsInventoryRepairChange | Problem | None:
    """Open a draft change with an AWS connection's repair policy

     Opens a draft pull request or merge request that adds the Terraform policy for the connection's
    refused reads to one `.tf` file in a connected repository. Repeating the request for the same file
    and policy returns the change that is already there. Takes a fresh browser session of an
    organization administrator.

    Args:
        org_id (UUID):
        conn_id (UUID):
        body (OpenAwsInventoryRepairChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsInventoryRepairChange | Problem
    """

    return sync_detailed(
        org_id=org_id,
        conn_id=conn_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    body: OpenAwsInventoryRepairChange,
) -> Response[AwsInventoryRepairChange | Problem]:
    """Open a draft change with an AWS connection's repair policy

     Opens a draft pull request or merge request that adds the Terraform policy for the connection's
    refused reads to one `.tf` file in a connected repository. Repeating the request for the same file
    and policy returns the change that is already there. Takes a fresh browser session of an
    organization administrator.

    Args:
        org_id (UUID):
        conn_id (UUID):
        body (OpenAwsInventoryRepairChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsInventoryRepairChange | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    body: OpenAwsInventoryRepairChange,
) -> AwsInventoryRepairChange | Problem | None:
    """Open a draft change with an AWS connection's repair policy

     Opens a draft pull request or merge request that adds the Terraform policy for the connection's
    refused reads to one `.tf` file in a connected repository. Repeating the request for the same file
    and policy returns the change that is already there. Takes a fresh browser session of an
    organization administrator.

    Args:
        org_id (UUID):
        conn_id (UUID):
        body (OpenAwsInventoryRepairChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsInventoryRepairChange | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            conn_id=conn_id,
            client=client,
            body=body,
        )
    ).parsed
