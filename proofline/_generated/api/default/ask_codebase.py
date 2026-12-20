from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.ask_codebase import AskCodebase
from ...models.codebase_environment_question import CodebaseEnvironmentQuestion
from ...models.codebase_question_result import CodebaseQuestionResult
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: AskCodebase,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/codebase-questions".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> CodebaseEnvironmentQuestion | CodebaseQuestionResult:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_codebase_question_response_type_0 = (
                    CodebaseQuestionResult.from_dict(data)
                )

                return componentsschemas_codebase_question_response_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_codebase_question_response_type_1 = (
                CodebaseEnvironmentQuestion.from_dict(data)
            )

            return componentsschemas_codebase_question_response_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem]:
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
    body: AskCodebase,
) -> Response[CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem]:
    """Ask a bounded codebase question

     Asks one code question against a repository in the selected organization at an optional full
    40-character commit SHA (or the repository's newest eligible indexed or wiki revision) and waits up
    to 20 seconds for the answer without holding a database connection. Returns masked untrusted answer
    text and citations, or an environment-question pointer without starting an investigation. Counts as
    10 requests in the token's minute window, uses bounded concurrency, and re-verifies the credential,
    repository identity and current provider access before releasing the result.

    Args:
        org_id (UUID):
        body (AskCodebase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem]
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
    body: AskCodebase,
) -> CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem | None:
    """Ask a bounded codebase question

     Asks one code question against a repository in the selected organization at an optional full
    40-character commit SHA (or the repository's newest eligible indexed or wiki revision) and waits up
    to 20 seconds for the answer without holding a database connection. Returns masked untrusted answer
    text and citations, or an environment-question pointer without starting an investigation. Counts as
    10 requests in the token's minute window, uses bounded concurrency, and re-verifies the credential,
    repository identity and current provider access before releasing the result.

    Args:
        org_id (UUID):
        body (AskCodebase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem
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
    body: AskCodebase,
) -> Response[CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem]:
    """Ask a bounded codebase question

     Asks one code question against a repository in the selected organization at an optional full
    40-character commit SHA (or the repository's newest eligible indexed or wiki revision) and waits up
    to 20 seconds for the answer without holding a database connection. Returns masked untrusted answer
    text and citations, or an environment-question pointer without starting an investigation. Counts as
    10 requests in the token's minute window, uses bounded concurrency, and re-verifies the credential,
    repository identity and current provider access before releasing the result.

    Args:
        org_id (UUID):
        body (AskCodebase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem]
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
    body: AskCodebase,
) -> CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem | None:
    """Ask a bounded codebase question

     Asks one code question against a repository in the selected organization at an optional full
    40-character commit SHA (or the repository's newest eligible indexed or wiki revision) and waits up
    to 20 seconds for the answer without holding a database connection. Returns masked untrusted answer
    text and citations, or an environment-question pointer without starting an investigation. Counts as
    10 requests in the token's minute window, uses bounded concurrency, and re-verifies the credential,
    repository identity and current provider access before releasing the result.

    Args:
        org_id (UUID):
        body (AskCodebase):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CodebaseEnvironmentQuestion | CodebaseQuestionResult | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
