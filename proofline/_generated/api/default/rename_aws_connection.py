from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.aws_connection_rename import AwsConnectionRename
from ...models.aws_connection_rename_receipt import AwsConnectionRenameReceipt
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    connection_id: UUID,
    *,
    body: AwsConnectionRename,
    if_match: str,
    idempotency_key: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    headers["Idempotency-Key"] = str(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/connections/{connection_id}".format(
            org_id=quote(str(org_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem:
    if response.status_code == 200:
        response_200 = AwsConnectionRenameReceipt.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 409:
        response_409 = RequestIdConflictProblem.from_dict(response.json())

        return response_409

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
) -> Response[AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AwsConnectionRename,
    if_match: str,
    idempotency_key: UUID,
) -> Response[AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem]:
    """Set or clear an AWS connection's display name

     Requires permission to manage integrations across the organization. Send the AWS row's quoted
    revision in If-Match and a request UUID in Idempotency-Key. An authorized retry returns the original
    receipt. The edit applies immediately and changes only the display name.

    Args:
        org_id (UUID): Organization that owns the connection.
        connection_id (UUID): The ID of the recorded connection in this organization.
        if_match (str):
        idempotency_key (UUID):
        body (AwsConnectionRename):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AwsConnectionRename,
    if_match: str,
    idempotency_key: UUID,
) -> AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem | None:
    """Set or clear an AWS connection's display name

     Requires permission to manage integrations across the organization. Send the AWS row's quoted
    revision in If-Match and a request UUID in Idempotency-Key. An authorized retry returns the original
    receipt. The edit applies immediately and changes only the display name.

    Args:
        org_id (UUID): Organization that owns the connection.
        connection_id (UUID): The ID of the recorded connection in this organization.
        if_match (str):
        idempotency_key (UUID):
        body (AwsConnectionRename):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem
    """

    return sync_detailed(
        org_id=org_id,
        connection_id=connection_id,
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AwsConnectionRename,
    if_match: str,
    idempotency_key: UUID,
) -> Response[AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem]:
    """Set or clear an AWS connection's display name

     Requires permission to manage integrations across the organization. Send the AWS row's quoted
    revision in If-Match and a request UUID in Idempotency-Key. An authorized retry returns the original
    receipt. The edit applies immediately and changes only the display name.

    Args:
        org_id (UUID): Organization that owns the connection.
        connection_id (UUID): The ID of the recorded connection in this organization.
        if_match (str):
        idempotency_key (UUID):
        body (AwsConnectionRename):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: AwsConnectionRename,
    if_match: str,
    idempotency_key: UUID,
) -> AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem | None:
    """Set or clear an AWS connection's display name

     Requires permission to manage integrations across the organization. Send the AWS row's quoted
    revision in If-Match and a request UUID in Idempotency-Key. An authorized retry returns the original
    receipt. The edit applies immediately and changes only the display name.

    Args:
        org_id (UUID): Organization that owns the connection.
        connection_id (UUID): The ID of the recorded connection in this organization.
        if_match (str):
        idempotency_key (UUID):
        body (AwsConnectionRename):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsConnectionRenameReceipt | Problem | RequestIdConflictProblem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            connection_id=connection_id,
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
