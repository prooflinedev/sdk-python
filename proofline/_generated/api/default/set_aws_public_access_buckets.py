from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.aws_connection_view import AwsConnectionView
from ...models.problem import Problem
from ...models.set_aws_public_access_buckets_request import SetAwsPublicAccessBucketsRequest
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    conn_id: UUID,
    *,
    body: SetAwsPublicAccessBucketsRequest,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/connections/aws/{conn_id}/public-access-buckets".format(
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
) -> AwsConnectionView | Problem:
    if response.status_code == 200:
        response_200 = AwsConnectionView.from_dict(response.json())

        return response_200

    if response.status_code == 412:
        response_412 = Problem.from_dict(response.json())

        return response_412

    if response.status_code == 428:
        response_428 = Problem.from_dict(response.json())

        return response_428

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
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetAwsPublicAccessBucketsRequest,
    if_match: str,
) -> Response[AwsConnectionView | Problem]:
    """Choose S3 buckets for public access block reads

     Requires a fresh administrator browser session for integration_trust approval. Changes the setup
    recorded in Proofline. Installing or updating the role in AWS is a separate step.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_match (str):
        body (SetAwsPublicAccessBucketsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsConnectionView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        body=body,
        if_match=if_match,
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
    body: SetAwsPublicAccessBucketsRequest,
    if_match: str,
) -> AwsConnectionView | Problem | None:
    """Choose S3 buckets for public access block reads

     Requires a fresh administrator browser session for integration_trust approval. Changes the setup
    recorded in Proofline. Installing or updating the role in AWS is a separate step.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_match (str):
        body (SetAwsPublicAccessBucketsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsConnectionView | Problem
    """

    return sync_detailed(
        org_id=org_id,
        conn_id=conn_id,
        client=client,
        body=body,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetAwsPublicAccessBucketsRequest,
    if_match: str,
) -> Response[AwsConnectionView | Problem]:
    """Choose S3 buckets for public access block reads

     Requires a fresh administrator browser session for integration_trust approval. Changes the setup
    recorded in Proofline. Installing or updating the role in AWS is a separate step.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_match (str):
        body (SetAwsPublicAccessBucketsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsConnectionView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        conn_id=conn_id,
        body=body,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    conn_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SetAwsPublicAccessBucketsRequest,
    if_match: str,
) -> AwsConnectionView | Problem | None:
    """Choose S3 buckets for public access block reads

     Requires a fresh administrator browser session for integration_trust approval. Changes the setup
    recorded in Proofline. Installing or updating the role in AWS is a separate step.

    Args:
        org_id (UUID):
        conn_id (UUID):
        if_match (str):
        body (SetAwsPublicAccessBucketsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsConnectionView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            conn_id=conn_id,
            client=client,
            body=body,
            if_match=if_match,
        )
    ).parsed
