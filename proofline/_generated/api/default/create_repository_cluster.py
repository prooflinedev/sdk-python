from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cluster_revision_ref import ClusterRevisionRef
from ...models.create_cluster import CreateCluster
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: CreateCluster,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repository-clusters".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ClusterRevisionRef | Problem:
    if response.status_code == 201:
        response_201 = ClusterRevisionRef.from_dict(response.json())

        return response_201

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ClusterRevisionRef | Problem]:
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
    body: CreateCluster,
) -> Response[ClusterRevisionRef | Problem]:
    """Create a repository cluster

     Creates a repository cluster with 1 to 20 of this organization's available repositories, recording
    revision 1 and an audit event in one transaction. Retrying with the same `request_id` and payload
    returns the original revision. Requires a fresh browser session of an organization administrator;
    bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        body (CreateCluster): A new cluster. A retry with the same request ID returns the revision
            the
             first attempt wrote.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClusterRevisionRef | Problem]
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
    body: CreateCluster,
) -> ClusterRevisionRef | Problem | None:
    """Create a repository cluster

     Creates a repository cluster with 1 to 20 of this organization's available repositories, recording
    revision 1 and an audit event in one transaction. Retrying with the same `request_id` and payload
    returns the original revision. Requires a fresh browser session of an organization administrator;
    bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        body (CreateCluster): A new cluster. A retry with the same request ID returns the revision
            the
             first attempt wrote.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClusterRevisionRef | Problem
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
    body: CreateCluster,
) -> Response[ClusterRevisionRef | Problem]:
    """Create a repository cluster

     Creates a repository cluster with 1 to 20 of this organization's available repositories, recording
    revision 1 and an audit event in one transaction. Retrying with the same `request_id` and payload
    returns the original revision. Requires a fresh browser session of an organization administrator;
    bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        body (CreateCluster): A new cluster. A retry with the same request ID returns the revision
            the
             first attempt wrote.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClusterRevisionRef | Problem]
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
    body: CreateCluster,
) -> ClusterRevisionRef | Problem | None:
    """Create a repository cluster

     Creates a repository cluster with 1 to 20 of this organization's available repositories, recording
    revision 1 and an audit event in one transaction. Retrying with the same `request_id` and payload
    returns the original revision. Requires a fresh browser session of an organization administrator;
    bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        body (CreateCluster): A new cluster. A retry with the same request ID returns the revision
            the
             first attempt wrote.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClusterRevisionRef | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
