from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.archive_cluster import ArchiveCluster
from ...models.cluster_revision_ref import ClusterRevisionRef
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    cluster_id: UUID,
    *,
    body: ArchiveCluster,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repository-clusters/{cluster_id}/archive".format(
            org_id=quote(str(org_id), safe=""),
            cluster_id=quote(str(cluster_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ClusterRevisionRef | Problem:
    if response.status_code == 200:
        response_200 = ClusterRevisionRef.from_dict(response.json())

        return response_200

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
    cluster_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ArchiveCluster,
) -> Response[ClusterRevisionRef | Problem]:
    """Archive a repository cluster

     Appends a final archived revision with no members against `expected_revision`. Archived clusters
    cannot change and keep their revision history. Requires a fresh browser session of an organization
    administrator; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (ArchiveCluster): Closes a cluster with a final revision that names no member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClusterRevisionRef | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cluster_id=cluster_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    cluster_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ArchiveCluster,
) -> ClusterRevisionRef | Problem | None:
    """Archive a repository cluster

     Appends a final archived revision with no members against `expected_revision`. Archived clusters
    cannot change and keep their revision history. Requires a fresh browser session of an organization
    administrator; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (ArchiveCluster): Closes a cluster with a final revision that names no member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClusterRevisionRef | Problem
    """

    return sync_detailed(
        org_id=org_id,
        cluster_id=cluster_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    cluster_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ArchiveCluster,
) -> Response[ClusterRevisionRef | Problem]:
    """Archive a repository cluster

     Appends a final archived revision with no members against `expected_revision`. Archived clusters
    cannot change and keep their revision history. Requires a fresh browser session of an organization
    administrator; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (ArchiveCluster): Closes a cluster with a final revision that names no member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClusterRevisionRef | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cluster_id=cluster_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    cluster_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ArchiveCluster,
) -> ClusterRevisionRef | Problem | None:
    """Archive a repository cluster

     Appends a final archived revision with no members against `expected_revision`. Archived clusters
    cannot change and keep their revision history. Requires a fresh browser session of an organization
    administrator; bearer, agent and setup tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (ArchiveCluster): Closes a cluster with a final revision that names no member.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClusterRevisionRef | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            cluster_id=cluster_id,
            client=client,
            body=body,
        )
    ).parsed
