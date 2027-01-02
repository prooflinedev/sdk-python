from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agentic_qa_finding_detail import AgenticQaFindingDetail
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    series_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/agentic-qa/findings/{series_id}".format(
            org_id=quote(str(org_id), safe=""),
            series_id=quote(str(series_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgenticQaFindingDetail | Problem:
    if response.status_code == 200:
        response_200 = AgenticQaFindingDetail.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgenticQaFindingDetail | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    series_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AgenticQaFindingDetail | Problem]:
    """Read an Agentic QA finding

     Requires Agentic QA private beta admission and QA read access. Returns the report, verdicts and any
    visible filed issue. Returns 404 unless the caller can read every repository behind the evidence.

    Args:
        org_id (UUID):
        series_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgenticQaFindingDetail | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        series_id=series_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    series_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AgenticQaFindingDetail | Problem | None:
    """Read an Agentic QA finding

     Requires Agentic QA private beta admission and QA read access. Returns the report, verdicts and any
    visible filed issue. Returns 404 unless the caller can read every repository behind the evidence.

    Args:
        org_id (UUID):
        series_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgenticQaFindingDetail | Problem
    """

    return sync_detailed(
        org_id=org_id,
        series_id=series_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    series_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[AgenticQaFindingDetail | Problem]:
    """Read an Agentic QA finding

     Requires Agentic QA private beta admission and QA read access. Returns the report, verdicts and any
    visible filed issue. Returns 404 unless the caller can read every repository behind the evidence.

    Args:
        org_id (UUID):
        series_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgenticQaFindingDetail | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        series_id=series_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    series_id: UUID,
    *,
    client: AuthenticatedClient,
) -> AgenticQaFindingDetail | Problem | None:
    """Read an Agentic QA finding

     Requires Agentic QA private beta admission and QA read access. Returns the report, verdicts and any
    visible filed issue. Returns 404 unless the caller can read every repository behind the evidence.

    Args:
        org_id (UUID):
        series_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgenticQaFindingDetail | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            series_id=series_id,
            client=client,
        )
    ).parsed
