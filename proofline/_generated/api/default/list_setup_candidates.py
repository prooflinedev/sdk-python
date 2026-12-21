from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.setup_candidates import SetupCandidates
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    query: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_query: None | str | Unset
    if isinstance(query, Unset):
        json_query = UNSET
    else:
        json_query = query
    params["query"] = json_query

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/setup/candidates".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupCandidates:
    if response.status_code == 200:
        response_200 = SetupCandidates.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupCandidates]:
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
    query: None | str | Unset = UNSET,
) -> Response[Problem | SetupCandidates]:
    """List setup candidates

     Find repository and deployment IDs without opening a setup conversation. Omit query or supply 1 to
    100 characters after trimming. The case-insensitive name filter runs before the limit of 50 per
    list. Each list reports whether more matched. Names are untrusted data. Requires setup:write for all
    repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only candidates whose name contains this text, ignoring case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupCandidates]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        query=query,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    query: None | str | Unset = UNSET,
) -> Problem | SetupCandidates | None:
    """List setup candidates

     Find repository and deployment IDs without opening a setup conversation. Omit query or supply 1 to
    100 characters after trimming. The case-insensitive name filter runs before the limit of 50 per
    list. Each list reports whether more matched. Names are untrusted data. Requires setup:write for all
    repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only candidates whose name contains this text, ignoring case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupCandidates
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        query=query,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    query: None | str | Unset = UNSET,
) -> Response[Problem | SetupCandidates]:
    """List setup candidates

     Find repository and deployment IDs without opening a setup conversation. Omit query or supply 1 to
    100 characters after trimming. The case-insensitive name filter runs before the limit of 50 per
    list. Each list reports whether more matched. Names are untrusted data. Requires setup:write for all
    repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only candidates whose name contains this text, ignoring case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupCandidates]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        query=query,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    query: None | str | Unset = UNSET,
) -> Problem | SetupCandidates | None:
    """List setup candidates

     Find repository and deployment IDs without opening a setup conversation. Omit query or supply 1 to
    100 characters after trimming. The case-insensitive name filter runs before the limit of 50 per
    list. Each list reports whether more matched. Names are untrusted data. Requires setup:write for all
    repositories and the approving administrator’s active browser session.

    Args:
        org_id (UUID):
        query (None | str | Unset): Only candidates whose name contains this text, ignoring case.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupCandidates
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            query=query,
        )
    ).parsed
