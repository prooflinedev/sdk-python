from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.secret_value import SecretValue
from ...models.stored_secret import StoredSecret
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    name: str,
    *,
    body: SecretValue,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v2/organizations/{org_id}/secrets/{name}".format(
            org_id=quote(str(org_id), safe=""),
            name=quote(str(name), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | StoredSecret:
    if response.status_code == 200:
        response_200 = StoredSecret.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | StoredSecret]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
    body: SecretValue,
) -> Response[Problem | StoredSecret]:
    """Store a secret (deprecated)

     Deprecated compatibility alias for `set_organization_secret` (`PUT
    /v2/orgs/{org_id}/secrets/{name}`). Use `set_organization_secret` instead; this path remains
    callable through one SDK release before retirement. Stores a value under a name in the organization
    and replaces any earlier value of that name. The operation is write-only: no response returns the
    value, and configuration documents refer to the secret by name. A name starts with an ASCII letter
    and continues with letters, digits, `_` or `-`, up to 64 characters. Returns the name alone.

    Args:
        org_id (UUID):
        name (str): The secret's name: an ASCII letter, then ASCII letters, digits, `_` or `-`,
             at most 64 characters.
        body (SecretValue): The value to store under the secret's name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | StoredSecret]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        name=name,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
    body: SecretValue,
) -> Problem | StoredSecret | None:
    """Store a secret (deprecated)

     Deprecated compatibility alias for `set_organization_secret` (`PUT
    /v2/orgs/{org_id}/secrets/{name}`). Use `set_organization_secret` instead; this path remains
    callable through one SDK release before retirement. Stores a value under a name in the organization
    and replaces any earlier value of that name. The operation is write-only: no response returns the
    value, and configuration documents refer to the secret by name. A name starts with an ASCII letter
    and continues with letters, digits, `_` or `-`, up to 64 characters. Returns the name alone.

    Args:
        org_id (UUID):
        name (str): The secret's name: an ASCII letter, then ASCII letters, digits, `_` or `-`,
             at most 64 characters.
        body (SecretValue): The value to store under the secret's name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | StoredSecret
    """

    return sync_detailed(
        org_id=org_id,
        name=name,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
    body: SecretValue,
) -> Response[Problem | StoredSecret]:
    """Store a secret (deprecated)

     Deprecated compatibility alias for `set_organization_secret` (`PUT
    /v2/orgs/{org_id}/secrets/{name}`). Use `set_organization_secret` instead; this path remains
    callable through one SDK release before retirement. Stores a value under a name in the organization
    and replaces any earlier value of that name. The operation is write-only: no response returns the
    value, and configuration documents refer to the secret by name. A name starts with an ASCII letter
    and continues with letters, digits, `_` or `-`, up to 64 characters. Returns the name alone.

    Args:
        org_id (UUID):
        name (str): The secret's name: an ASCII letter, then ASCII letters, digits, `_` or `-`,
             at most 64 characters.
        body (SecretValue): The value to store under the secret's name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | StoredSecret]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        name=name,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    name: str,
    *,
    client: AuthenticatedClient,
    body: SecretValue,
) -> Problem | StoredSecret | None:
    """Store a secret (deprecated)

     Deprecated compatibility alias for `set_organization_secret` (`PUT
    /v2/orgs/{org_id}/secrets/{name}`). Use `set_organization_secret` instead; this path remains
    callable through one SDK release before retirement. Stores a value under a name in the organization
    and replaces any earlier value of that name. The operation is write-only: no response returns the
    value, and configuration documents refer to the secret by name. A name starts with an ASCII letter
    and continues with letters, digits, `_` or `-`, up to 64 characters. Returns the name alone.

    Args:
        org_id (UUID):
        name (str): The secret's name: an ASCII letter, then ASCII letters, digits, `_` or `-`,
             at most 64 characters.
        body (SecretValue): The value to store under the secret's name.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | StoredSecret
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            name=name,
            client=client,
            body=body,
        )
    ).parsed
