from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.deleted_model_key import DeletedModelKey
from ...models.llm_provider import LlmProvider
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    provider: LlmProvider,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/model-keys/{provider}".format(
            org_id=quote(str(org_id), safe=""),
            provider=quote(str(provider), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeletedModelKey | Problem:
    if response.status_code == 200:
        response_200 = DeletedModelKey.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeletedModelKey | Problem]:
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
) -> Response[DeletedModelKey | Problem]:
    """Delete a model provider API key

     Deletes an organization's stored API key for a model provider when the provider is not currently
    selected by the organization or any repository. Requires a browser session holding the Manage models
    permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedModelKey | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        provider=provider,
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
) -> DeletedModelKey | Problem | None:
    """Delete a model provider API key

     Deletes an organization's stored API key for a model provider when the provider is not currently
    selected by the organization or any repository. Requires a browser session holding the Manage models
    permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedModelKey | Problem
    """

    return sync_detailed(
        org_id=org_id,
        provider=provider,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    provider: LlmProvider,
    *,
    client: AuthenticatedClient,
) -> Response[DeletedModelKey | Problem]:
    """Delete a model provider API key

     Deletes an organization's stored API key for a model provider when the provider is not currently
    selected by the organization or any repository. Requires a browser session holding the Manage models
    permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedModelKey | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        provider=provider,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    provider: LlmProvider,
    *,
    client: AuthenticatedClient,
) -> DeletedModelKey | Problem | None:
    """Delete a model provider API key

     Deletes an organization's stored API key for a model provider when the provider is not currently
    selected by the organization or any repository. Requires a browser session holding the Manage models
    permission.

    Args:
        org_id (UUID):
        provider (LlmProvider):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedModelKey | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            provider=provider,
            client=client,
        )
    ).parsed
