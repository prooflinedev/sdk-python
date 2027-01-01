from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.agentic_qa_finding_page import AgenticQaFindingPage
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    setup_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/agentic-qa/setups/{setup_id}/findings".format(
            org_id=quote(str(org_id), safe=""),
            setup_id=quote(str(setup_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgenticQaFindingPage | Problem:
    if response.status_code == 200:
        response_200 = AgenticQaFindingPage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgenticQaFindingPage | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    setup_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
) -> Response[AgenticQaFindingPage | Problem]:
    """List a setup's Agentic QA findings

     Requires Agentic QA private beta admission and QA read access. Returns verdicts and filing status in
    most recently observed order. Pass next_cursor as cursor until null. Findings outside the caller's
    repository access are omitted and set withheld.

    Args:
        org_id (UUID):
        setup_id (UUID):
        cursor (None | str | Unset): Pass the previous page's next_cursor to continue.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgenticQaFindingPage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        setup_id=setup_id,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    setup_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
) -> AgenticQaFindingPage | Problem | None:
    """List a setup's Agentic QA findings

     Requires Agentic QA private beta admission and QA read access. Returns verdicts and filing status in
    most recently observed order. Pass next_cursor as cursor until null. Findings outside the caller's
    repository access are omitted and set withheld.

    Args:
        org_id (UUID):
        setup_id (UUID):
        cursor (None | str | Unset): Pass the previous page's next_cursor to continue.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgenticQaFindingPage | Problem
    """

    return sync_detailed(
        org_id=org_id,
        setup_id=setup_id,
        client=client,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    setup_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
) -> Response[AgenticQaFindingPage | Problem]:
    """List a setup's Agentic QA findings

     Requires Agentic QA private beta admission and QA read access. Returns verdicts and filing status in
    most recently observed order. Pass next_cursor as cursor until null. Findings outside the caller's
    repository access are omitted and set withheld.

    Args:
        org_id (UUID):
        setup_id (UUID):
        cursor (None | str | Unset): Pass the previous page's next_cursor to continue.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgenticQaFindingPage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        setup_id=setup_id,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    setup_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
) -> AgenticQaFindingPage | Problem | None:
    """List a setup's Agentic QA findings

     Requires Agentic QA private beta admission and QA read access. Returns verdicts and filing status in
    most recently observed order. Pass next_cursor as cursor until null. Findings outside the caller's
    repository access are omitted and set withheld.

    Args:
        org_id (UUID):
        setup_id (UUID):
        cursor (None | str | Unset): Pass the previous page's next_cursor to continue.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgenticQaFindingPage | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            setup_id=setup_id,
            client=client,
            cursor=cursor,
        )
    ).parsed
