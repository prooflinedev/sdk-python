from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agentic_qa_run_result import AgenticQaRunResult
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    run_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/agentic-qa/runs/{run_id}".format(
            org_id=quote(str(org_id), safe=""),
            run_id=quote(str(run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgenticQaRunResult | Problem:
    if response.status_code == 200:
        response_200 = AgenticQaRunResult.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgenticQaRunResult | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    run_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AgenticQaRunResult | Problem]:
    """Read an Agentic QA run

     Requires Agentic QA private beta admission and QA read access. Returns when the run started, its
    coverage and end reason, and the credits it used.

    Args:
        org_id (UUID):
        run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgenticQaRunResult | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        run_id=run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    run_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AgenticQaRunResult | Problem | None:
    """Read an Agentic QA run

     Requires Agentic QA private beta admission and QA read access. Returns when the run started, its
    coverage and end reason, and the credits it used.

    Args:
        org_id (UUID):
        run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgenticQaRunResult | Problem
    """

    return sync_detailed(
        org_id=org_id,
        run_id=run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    run_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AgenticQaRunResult | Problem]:
    """Read an Agentic QA run

     Requires Agentic QA private beta admission and QA read access. Returns when the run started, its
    coverage and end reason, and the credits it used.

    Args:
        org_id (UUID):
        run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgenticQaRunResult | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        run_id=run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    run_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AgenticQaRunResult | Problem | None:
    """Read an Agentic QA run

     Requires Agentic QA private beta admission and QA read access. Returns when the run started, its
    coverage and end reason, and the credits it used.

    Args:
        org_id (UUID):
        run_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgenticQaRunResult | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            run_id=run_id,
            client=client,
        )
    ).parsed
