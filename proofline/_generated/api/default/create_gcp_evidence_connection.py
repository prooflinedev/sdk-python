from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_gcp_evidence_connection import CreateGcpEvidenceConnection
from ...models.gcp_evidence_connection import GcpEvidenceConnection
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: CreateGcpEvidenceConnection,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/connections/gcp/evidence".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GcpEvidenceConnection | Problem:
    if response.status_code == 200:
        response_200 = GcpEvidenceConnection.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GcpEvidenceConnection | Problem]:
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
    body: CreateGcpEvidenceConnection,
) -> Response[GcpEvidenceConnection | Problem]:
    """Connect a Google Cloud evidence source

     Connects a Google Cloud project as an evidence source for an environment's products. Takes a fresh
    browser session of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        body (CreateGcpEvidenceConnection):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GcpEvidenceConnection | Problem]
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
    body: CreateGcpEvidenceConnection,
) -> GcpEvidenceConnection | Problem | None:
    """Connect a Google Cloud evidence source

     Connects a Google Cloud project as an evidence source for an environment's products. Takes a fresh
    browser session of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        body (CreateGcpEvidenceConnection):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GcpEvidenceConnection | Problem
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
    body: CreateGcpEvidenceConnection,
) -> Response[GcpEvidenceConnection | Problem]:
    """Connect a Google Cloud evidence source

     Connects a Google Cloud project as an evidence source for an environment's products. Takes a fresh
    browser session of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        body (CreateGcpEvidenceConnection):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GcpEvidenceConnection | Problem]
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
    body: CreateGcpEvidenceConnection,
) -> GcpEvidenceConnection | Problem | None:
    """Connect a Google Cloud evidence source

     Connects a Google Cloud project as an evidence source for an environment's products. Takes a fresh
    browser session of an organization administrator, or of a GitLab group Owner during setup.

    Args:
        org_id (UUID):
        body (CreateGcpEvidenceConnection):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GcpEvidenceConnection | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
