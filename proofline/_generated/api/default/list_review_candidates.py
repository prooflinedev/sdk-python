from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.review_candidates import ReviewCandidates
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    search: None | str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_search: None | str | Unset
    if isinstance(search, Unset):
        json_search = UNSET
    else:
        json_search = search
    params["search"] = json_search

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/first-review-candidates".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ReviewCandidates:
    if response.status_code == 200:
        response_200 = ReviewCandidates.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ReviewCandidates]:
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
    search: None | str | Unset = UNSET,
) -> Response[Problem | ReviewCandidates]:
    """List first review candidates

     Returns up to 20 open pull requests or merge requests available for a first review, with the
    repository, number or IID, title and head SHA. Results show the most recently active changes first
    or the closest matches to `search`. Search by title, repository, number or author (GitHub login or
    GitLab username). `truncated` says that more match. Only repositories the token can read are listed.

    Args:
        org_id (UUID):
        search (None | str | Unset): Only open pull requests or merge requests whose title,
            repository or
             author contains this text, or whose number or IID it is. Omitted, the
             most recent ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewCandidates]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        search=search,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    search: None | str | Unset = UNSET,
) -> Problem | ReviewCandidates | None:
    """List first review candidates

     Returns up to 20 open pull requests or merge requests available for a first review, with the
    repository, number or IID, title and head SHA. Results show the most recently active changes first
    or the closest matches to `search`. Search by title, repository, number or author (GitHub login or
    GitLab username). `truncated` says that more match. Only repositories the token can read are listed.

    Args:
        org_id (UUID):
        search (None | str | Unset): Only open pull requests or merge requests whose title,
            repository or
             author contains this text, or whose number or IID it is. Omitted, the
             most recent ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewCandidates
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        search=search,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    search: None | str | Unset = UNSET,
) -> Response[Problem | ReviewCandidates]:
    """List first review candidates

     Returns up to 20 open pull requests or merge requests available for a first review, with the
    repository, number or IID, title and head SHA. Results show the most recently active changes first
    or the closest matches to `search`. Search by title, repository, number or author (GitHub login or
    GitLab username). `truncated` says that more match. Only repositories the token can read are listed.

    Args:
        org_id (UUID):
        search (None | str | Unset): Only open pull requests or merge requests whose title,
            repository or
             author contains this text, or whose number or IID it is. Omitted, the
             most recent ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewCandidates]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        search=search,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    search: None | str | Unset = UNSET,
) -> Problem | ReviewCandidates | None:
    """List first review candidates

     Returns up to 20 open pull requests or merge requests available for a first review, with the
    repository, number or IID, title and head SHA. Results show the most recently active changes first
    or the closest matches to `search`. Search by title, repository, number or author (GitHub login or
    GitLab username). `truncated` says that more match. Only repositories the token can read are listed.

    Args:
        org_id (UUID):
        search (None | str | Unset): Only open pull requests or merge requests whose title,
            repository or
             author contains this text, or whose number or IID it is. Omitted, the
             most recent ones.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewCandidates
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            search=search,
        )
    ).parsed
