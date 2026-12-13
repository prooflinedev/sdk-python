from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.invalid_file_validation_request import InvalidFileValidationRequest
from ...models.problem import Problem
from ...models.repository_file_validation import RepositoryFileValidation
from ...models.repository_file_validation_problem import RepositoryFileValidationProblem
from ...models.source_provider import SourceProvider
from ...models.validate_repository_configuration import ValidateRepositoryConfiguration
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    body: ValidateRepositoryConfiguration,
    full_name: str,
    host: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    params["full_name"] = full_name

    json_host: None | str | Unset
    if isinstance(host, Unset):
        json_host = UNSET
    else:
        json_host = host
    params["host"] = json_host

    json_provider: None | str | Unset
    if isinstance(provider, Unset):
        json_provider = UNSET
    elif isinstance(provider, SourceProvider):
        json_provider = provider.value
    else:
        json_provider = provider
    params["provider"] = json_provider

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repos/config:validate".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
):
    if response.status_code == 200:
        response_200 = RepositoryFileValidation.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = InvalidFileValidationRequest.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 422:
        response_422 = RepositoryFileValidationProblem.from_dict(response.json())

        return response_422

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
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
    body: ValidateRepositoryConfiguration,
    full_name: str,
    host: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
) -> Response[
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
]:
    """Validate a repository configuration file by full path

     Selects one linked repository by full_name inside the caller's repository grant. Supply provider and
    host together to select by source remote. Checks current repository write access, then validates the
    submitted YAML against the schema of the file version it declares. Success does not evaluate the
    repository's effective settings or the organization's review rules. Returns the same diagnostics as
    validation by repository ID and saves nothing.

    Args:
        org_id (UUID):
        full_name (str): Full path including every namespace segment.
        host (None | str | Unset):
        provider (None | SourceProvider | Unset): For a clone URL, supply both its provider and
            host.
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        full_name=full_name,
        host=host,
        provider=provider,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
    full_name: str,
    host: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
) -> (
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
    | None
):
    """Validate a repository configuration file by full path

     Selects one linked repository by full_name inside the caller's repository grant. Supply provider and
    host together to select by source remote. Checks current repository write access, then validates the
    submitted YAML against the schema of the file version it declares. Success does not evaluate the
    repository's effective settings or the organization's review rules. Returns the same diagnostics as
    validation by repository ID and saves nothing.

    Args:
        org_id (UUID):
        full_name (str): Full path including every namespace segment.
        host (None | str | Unset):
        provider (None | SourceProvider | Unset): For a clone URL, supply both its provider and
            host.
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
        full_name=full_name,
        host=host,
        provider=provider,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
    full_name: str,
    host: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
) -> Response[
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
]:
    """Validate a repository configuration file by full path

     Selects one linked repository by full_name inside the caller's repository grant. Supply provider and
    host together to select by source remote. Checks current repository write access, then validates the
    submitted YAML against the schema of the file version it declares. Success does not evaluate the
    repository's effective settings or the organization's review rules. Returns the same diagnostics as
    validation by repository ID and saves nothing.

    Args:
        org_id (UUID):
        full_name (str): Full path including every namespace segment.
        host (None | str | Unset):
        provider (None | SourceProvider | Unset): For a clone URL, supply both its provider and
            host.
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        full_name=full_name,
        host=host,
        provider=provider,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
    full_name: str,
    host: None | str | Unset = UNSET,
    provider: None | SourceProvider | Unset = UNSET,
) -> (
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
    | None
):
    """Validate a repository configuration file by full path

     Selects one linked repository by full_name inside the caller's repository grant. Supply provider and
    host together to select by source remote. Checks current repository write access, then validates the
    submitted YAML against the schema of the file version it declares. Success does not evaluate the
    repository's effective settings or the organization's review rules. Returns the same diagnostics as
    validation by repository ID and saves nothing.

    Args:
        org_id (UUID):
        full_name (str): Full path including every namespace segment.
        host (None | str | Unset):
        provider (None | SourceProvider | Unset): For a clone URL, supply both its provider and
            host.
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
            full_name=full_name,
            host=host,
            provider=provider,
        )
    ).parsed
