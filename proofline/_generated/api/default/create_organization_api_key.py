from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_token import CreateToken
from ...models.created_organization_api_key import CreatedOrganizationApiKey
from ...models.organization_api_key_receipt import OrganizationApiKeyReceipt
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: CreateToken,
    idempotency_key: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = str(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/api-keys".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem:
    if response.status_code == 200:
        response_200 = OrganizationApiKeyReceipt.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = CreatedOrganizationApiKey.from_dict(response.json())

        return response_201

    if response.status_code == 409:
        response_409 = RequestIdConflictProblem.from_dict(response.json())

        return response_409

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem
]:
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
    body: CreateToken,
    idempotency_key: UUID,
) -> Response[
    CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem
]:
    """Create an organization API key

     Requires a fresh browser session of the organization's own administrator. The 201 response shows the
    key's value once. A replay by the same administrator returns only the original key ID. Send a new
    request ID when the input changes.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (CreateToken):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateToken,
    idempotency_key: UUID,
) -> (
    CreatedOrganizationApiKey
    | OrganizationApiKeyReceipt
    | Problem
    | RequestIdConflictProblem
    | None
):
    """Create an organization API key

     Requires a fresh browser session of the organization's own administrator. The 201 response shows the
    key's value once. A replay by the same administrator returns only the original key ID. Send a new
    request ID when the input changes.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (CreateToken):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateToken,
    idempotency_key: UUID,
) -> Response[
    CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem
]:
    """Create an organization API key

     Requires a fresh browser session of the organization's own administrator. The 201 response shows the
    key's value once. A replay by the same administrator returns only the original key ID. Send a new
    request ID when the input changes.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (CreateToken):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreateToken,
    idempotency_key: UUID,
) -> (
    CreatedOrganizationApiKey
    | OrganizationApiKeyReceipt
    | Problem
    | RequestIdConflictProblem
    | None
):
    """Create an organization API key

     Requires a fresh browser session of the organization's own administrator. The 201 response shows the
    key's value once. A replay by the same administrator returns only the original key ID. Send a new
    request ID when the input changes.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (CreateToken):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedOrganizationApiKey | OrganizationApiKeyReceipt | Problem | RequestIdConflictProblem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
