from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.postgres_catalog_binding_request import PostgresCatalogBindingRequest
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...models.revisioned_postgres_catalog_binding import RevisionedPostgresCatalogBinding
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    *,
    body: PostgresCatalogBindingRequest,
    idempotency_key: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = str(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/postgres-catalog-bindings".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding:
    if response.status_code == 201:
        response_201 = RevisionedPostgresCatalogBinding.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = RequestIdConflictProblem.from_dict(response.json())

        return response_409

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostgresCatalogBindingRequest,
    idempotency_key: UUID,
) -> Response[Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding]:
    """Register a PostgreSQL catalog binding

     Registers a database whose catalog one CI job of an enabled repository may upload. A GitHub
    repository names a workflow under .github/workflows/; a GitLab project names a YAML file of the
    project. Requires an organization administrator in a fresh browser session. A bearer, agent or setup
    token gets not_authorized, because binding changes need integration_trust approval. Send a request
    UUID in Idempotency-Key; repeating it returns the same binding.

    Args:
        org_id (UUID):
        env_id (UUID):
        idempotency_key (UUID):
        body (PostgresCatalogBindingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostgresCatalogBindingRequest,
    idempotency_key: UUID,
) -> Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding | None:
    """Register a PostgreSQL catalog binding

     Registers a database whose catalog one CI job of an enabled repository may upload. A GitHub
    repository names a workflow under .github/workflows/; a GitLab project names a YAML file of the
    project. Requires an organization administrator in a fresh browser session. A bearer, agent or setup
    token gets not_authorized, because binding changes need integration_trust approval. Send a request
    UUID in Idempotency-Key; repeating it returns the same binding.

    Args:
        org_id (UUID):
        env_id (UUID):
        idempotency_key (UUID):
        body (PostgresCatalogBindingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostgresCatalogBindingRequest,
    idempotency_key: UUID,
) -> Response[Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding]:
    """Register a PostgreSQL catalog binding

     Registers a database whose catalog one CI job of an enabled repository may upload. A GitHub
    repository names a workflow under .github/workflows/; a GitLab project names a YAML file of the
    project. Requires an organization administrator in a fresh browser session. A bearer, agent or setup
    token gets not_authorized, because binding changes need integration_trust approval. Send a request
    UUID in Idempotency-Key; repeating it returns the same binding.

    Args:
        org_id (UUID):
        env_id (UUID):
        idempotency_key (UUID):
        body (PostgresCatalogBindingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PostgresCatalogBindingRequest,
    idempotency_key: UUID,
) -> Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding | None:
    """Register a PostgreSQL catalog binding

     Registers a database whose catalog one CI job of an enabled repository may upload. A GitHub
    repository names a workflow under .github/workflows/; a GitLab project names a YAML file of the
    project. Requires an organization administrator in a fresh browser session. A bearer, agent or setup
    token gets not_authorized, because binding changes need integration_trust approval. Send a request
    UUID in Idempotency-Key; repeating it returns the same binding.

    Args:
        org_id (UUID):
        env_id (UUID):
        idempotency_key (UUID):
        body (PostgresCatalogBindingRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RequestIdConflictProblem | RevisionedPostgresCatalogBinding
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
