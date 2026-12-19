from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.cluster_revision_ref import ClusterRevisionRef
from ...models.problem import Problem
from ...models.update_cluster import UpdateCluster
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    cluster_id: UUID,
    *,
    body: UpdateCluster,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/repository-clusters/{cluster_id}".format(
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
    body: UpdateCluster,
) -> Response[ClusterRevisionRef | Problem]:
    """Update a repository cluster

     Appends a new revision replacing the cluster's name and 1 to 20 available member repositories
    against `expected_revision`. Retrying with the same `request_id` and payload returns the recorded
    revision. Requires a fresh browser session of an organization administrator; bearer, agent and setup
    tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (UpdateCluster): A cluster's complete next name and member set, made against
             `expected_revision`.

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
    body: UpdateCluster,
) -> ClusterRevisionRef | Problem | None:
    """Update a repository cluster

     Appends a new revision replacing the cluster's name and 1 to 20 available member repositories
    against `expected_revision`. Retrying with the same `request_id` and payload returns the recorded
    revision. Requires a fresh browser session of an organization administrator; bearer, agent and setup
    tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (UpdateCluster): A cluster's complete next name and member set, made against
             `expected_revision`.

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
    body: UpdateCluster,
) -> Response[ClusterRevisionRef | Problem]:
    """Update a repository cluster

     Appends a new revision replacing the cluster's name and 1 to 20 available member repositories
    against `expected_revision`. Retrying with the same `request_id` and payload returns the recorded
    revision. Requires a fresh browser session of an organization administrator; bearer, agent and setup
    tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (UpdateCluster): A cluster's complete next name and member set, made against
             `expected_revision`.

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
    body: UpdateCluster,
) -> ClusterRevisionRef | Problem | None:
    """Update a repository cluster

     Appends a new revision replacing the cluster's name and 1 to 20 available member repositories
    against `expected_revision`. Retrying with the same `request_id` and payload returns the recorded
    revision. Requires a fresh browser session of an organization administrator; bearer, agent and setup
    tokens are refused.

    Args:
        org_id (UUID): Organization that owns the repository cluster.
        cluster_id (UUID): Stable ID of the repository cluster.
        body (UpdateCluster): A cluster's complete next name and member set, made against
             `expected_revision`.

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
