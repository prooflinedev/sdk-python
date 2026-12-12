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
from ...models.validate_repository_configuration import ValidateRepositoryConfiguration
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: ValidateRepositoryConfiguration,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/config:validate".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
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
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
) -> Response[
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
]:
    """Validate a repository configuration file

     Validates submitted .proofline.yaml against the schema of the file version it declares. Success does
    not evaluate the repository's effective settings or the organization's review rules. Requires
    current write access to this repository on its source host. Returns notices for a valid file or a
    422 invalid_configuration Problem with located errors. Saves nothing.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
) -> (
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
    | None
):
    """Validate a repository configuration file

     Validates submitted .proofline.yaml against the schema of the file version it declares. Success does
    not evaluate the repository's effective settings or the organization's review rules. Requires
    current write access to this repository on its source host. Returns notices for a valid file or a
    422 invalid_configuration Problem with located errors. Saves nothing.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
) -> Response[
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
]:
    """Validate a repository configuration file

     Validates submitted .proofline.yaml against the schema of the file version it declares. Success does
    not evaluate the repository's effective settings or the organization's review rules. Requires
    current write access to this repository on its source host. Returns notices for a valid file or a
    422 invalid_configuration Problem with located errors. Saves nothing.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ValidateRepositoryConfiguration):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvalidFileValidationRequest | Problem | RepositoryFileValidation | RepositoryFileValidationProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ValidateRepositoryConfiguration,
) -> (
    InvalidFileValidationRequest
    | Problem
    | RepositoryFileValidation
    | RepositoryFileValidationProblem
    | None
):
    """Validate a repository configuration file

     Validates submitted .proofline.yaml against the schema of the file version it declares. Success does
    not evaluate the repository's effective settings or the organization's review rules. Requires
    current write access to this repository on its source host. Returns notices for a valid file or a
    422 invalid_configuration Problem with located errors. Saves nothing.

    Args:
        org_id (UUID):
        repo_id (UUID):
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
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
