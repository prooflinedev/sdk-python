from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.remove_request import RemoveRequest
from ...models.resource_kind import ResourceKind
from ...models.resource_removed import ResourceRemoved
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    kind: ResourceKind,
    resource_id: UUID,
    *,
    body: RemoveRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/removals/{kind}/{resource_id}".format(
            org_id=quote(str(org_id), safe=""),
            kind=quote(str(kind), safe=""),
            resource_id=quote(str(resource_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ResourceRemoved:
    if response.status_code == 200:
        response_200 = ResourceRemoved.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ResourceRemoved]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    kind: ResourceKind,
    resource_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RemoveRequest,
) -> Response[Problem | ResourceRemoved]:
    """Remove a resource from the organization

     Removes an environment, cloud connection, or repository link from Proofline after explicit
    confirmation while retaining history. Takes a fresh browser session of an organization
    administrator.

    Args:
        org_id (UUID):
        kind (ResourceKind):
        resource_id (UUID):
        body (RemoveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ResourceRemoved]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        kind=kind,
        resource_id=resource_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    kind: ResourceKind,
    resource_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RemoveRequest,
) -> Problem | ResourceRemoved | None:
    """Remove a resource from the organization

     Removes an environment, cloud connection, or repository link from Proofline after explicit
    confirmation while retaining history. Takes a fresh browser session of an organization
    administrator.

    Args:
        org_id (UUID):
        kind (ResourceKind):
        resource_id (UUID):
        body (RemoveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ResourceRemoved
    """

    return sync_detailed(
        org_id=org_id,
        kind=kind,
        resource_id=resource_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    kind: ResourceKind,
    resource_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RemoveRequest,
) -> Response[Problem | ResourceRemoved]:
    """Remove a resource from the organization

     Removes an environment, cloud connection, or repository link from Proofline after explicit
    confirmation while retaining history. Takes a fresh browser session of an organization
    administrator.

    Args:
        org_id (UUID):
        kind (ResourceKind):
        resource_id (UUID):
        body (RemoveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ResourceRemoved]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        kind=kind,
        resource_id=resource_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    kind: ResourceKind,
    resource_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RemoveRequest,
) -> Problem | ResourceRemoved | None:
    """Remove a resource from the organization

     Removes an environment, cloud connection, or repository link from Proofline after explicit
    confirmation while retaining history. Takes a fresh browser session of an organization
    administrator.

    Args:
        org_id (UUID):
        kind (ResourceKind):
        resource_id (UUID):
        body (RemoveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ResourceRemoved
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            kind=kind,
            resource_id=resource_id,
            client=client,
            body=body,
        )
    ).parsed
