from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.credential_summary import CredentialSummary
from ...models.llm_provider import LlmProvider
from ...models.problem import Problem
from ...models.put_model_key_request import PutModelKeyRequest
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    provider: LlmProvider,
    *,
    body: PutModelKeyRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/model-keys/{provider}".format(
            org_id=quote(str(org_id), safe=""),
            provider=quote(str(provider), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CredentialSummary | Problem:
    if response.status_code == 200:
        response_200 = CredentialSummary.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CredentialSummary | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    provider: LlmProvider,
    *,
    client: AuthenticatedClient,
    body: PutModelKeyRequest,
) -> Response[CredentialSummary | Problem]:
    """Store a model provider API key

     Stores or rotates an organization's write-only API key for a model provider. The key is stored
    encrypted and never returned in responses or logs. Requires a browser session holding the Manage
    models permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):
        body (PutModelKeyRequest): Write-only API key payload for a model provider.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CredentialSummary | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        provider=provider,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    provider: LlmProvider,
    *,
    client: AuthenticatedClient,
    body: PutModelKeyRequest,
) -> CredentialSummary | Problem | None:
    """Store a model provider API key

     Stores or rotates an organization's write-only API key for a model provider. The key is stored
    encrypted and never returned in responses or logs. Requires a browser session holding the Manage
    models permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):
        body (PutModelKeyRequest): Write-only API key payload for a model provider.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CredentialSummary | Problem
    """

    return sync_detailed(
        org_id=org_id,
        provider=provider,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    provider: LlmProvider,
    *,
    client: AuthenticatedClient,
    body: PutModelKeyRequest,
) -> Response[CredentialSummary | Problem]:
    """Store a model provider API key

     Stores or rotates an organization's write-only API key for a model provider. The key is stored
    encrypted and never returned in responses or logs. Requires a browser session holding the Manage
    models permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):
        body (PutModelKeyRequest): Write-only API key payload for a model provider.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CredentialSummary | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        provider=provider,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    provider: LlmProvider,
    *,
    client: AuthenticatedClient,
    body: PutModelKeyRequest,
) -> CredentialSummary | Problem | None:
    """Store a model provider API key

     Stores or rotates an organization's write-only API key for a model provider. The key is stored
    encrypted and never returned in responses or logs. Requires a browser session holding the Manage
    models permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):
        body (PutModelKeyRequest): Write-only API key payload for a model provider.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CredentialSummary | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            provider=provider,
            client=client,
            body=body,
        )
    ).parsed
