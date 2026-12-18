from http import HTTPStatus
from typing import Any, Literal
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.learning_page import LearningPage
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
    status: Literal["proposed"] | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_repository_id: None | str | Unset
    if isinstance(repository_id, Unset):
        json_repository_id = UNSET
    elif isinstance(repository_id, UUID):
        json_repository_id = str(repository_id)
    else:
        json_repository_id = repository_id
    params["repository_id"] = json_repository_id

    json_status: Literal["proposed"] | None | Unset
    if isinstance(status, Unset):
        json_status = UNSET
    else:
        json_status = status
    params["status"] = json_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/learnings".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LearningPage | Problem:
    if response.status_code == 200:
        response_200 = LearningPage.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[LearningPage | Problem]:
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
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
    status: Literal["proposed"] | None | Unset = UNSET,
) -> Response[LearningPage | Problem]:
    """List evidence-backed learnings

     Lists learnings the caller can read. GitHub and GitHub Enterprise Server repositories must be linked
    and unarchived. GitLab projects require a browser session with the caller's own GitLab grant to read
    a project the connected group still selects. The list includes every status unless `status` filters
    them. Organization learnings come first, then repository learnings by repository ID. The unique
    normalized sentence key orders learnings within each scope. Use `next_cursor` with the same
    repository and status filters to continue. When `reviews_read_review_md` is false, approval can
    still open a GitHub pull request or GitLab merge request to update `REVIEW.md`, but reviews ignore
    the file.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continue with the previous page's next_cursor and the same
            repository and status filters.
        limit (int | None | Unset): Proposals per page, from 1 to 100. Defaults to 50.
        repository_id (None | Unset | UUID): List only this repository's proposals.
        status (Literal['proposed'] | None | Unset): List only learnings with this status. Omit it
            to list every status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LearningPage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        limit=limit,
        repository_id=repository_id,
        status=status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
    status: Literal["proposed"] | None | Unset = UNSET,
) -> LearningPage | Problem | None:
    """List evidence-backed learnings

     Lists learnings the caller can read. GitHub and GitHub Enterprise Server repositories must be linked
    and unarchived. GitLab projects require a browser session with the caller's own GitLab grant to read
    a project the connected group still selects. The list includes every status unless `status` filters
    them. Organization learnings come first, then repository learnings by repository ID. The unique
    normalized sentence key orders learnings within each scope. Use `next_cursor` with the same
    repository and status filters to continue. When `reviews_read_review_md` is false, approval can
    still open a GitHub pull request or GitLab merge request to update `REVIEW.md`, but reviews ignore
    the file.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continue with the previous page's next_cursor and the same
            repository and status filters.
        limit (int | None | Unset): Proposals per page, from 1 to 100. Defaults to 50.
        repository_id (None | Unset | UUID): List only this repository's proposals.
        status (Literal['proposed'] | None | Unset): List only learnings with this status. Omit it
            to list every status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LearningPage | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        cursor=cursor,
        limit=limit,
        repository_id=repository_id,
        status=status,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
    status: Literal["proposed"] | None | Unset = UNSET,
) -> Response[LearningPage | Problem]:
    """List evidence-backed learnings

     Lists learnings the caller can read. GitHub and GitHub Enterprise Server repositories must be linked
    and unarchived. GitLab projects require a browser session with the caller's own GitLab grant to read
    a project the connected group still selects. The list includes every status unless `status` filters
    them. Organization learnings come first, then repository learnings by repository ID. The unique
    normalized sentence key orders learnings within each scope. Use `next_cursor` with the same
    repository and status filters to continue. When `reviews_read_review_md` is false, approval can
    still open a GitHub pull request or GitLab merge request to update `REVIEW.md`, but reviews ignore
    the file.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continue with the previous page's next_cursor and the same
            repository and status filters.
        limit (int | None | Unset): Proposals per page, from 1 to 100. Defaults to 50.
        repository_id (None | Unset | UUID): List only this repository's proposals.
        status (Literal['proposed'] | None | Unset): List only learnings with this status. Omit it
            to list every status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LearningPage | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        limit=limit,
        repository_id=repository_id,
        status=status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
    status: Literal["proposed"] | None | Unset = UNSET,
) -> LearningPage | Problem | None:
    """List evidence-backed learnings

     Lists learnings the caller can read. GitHub and GitHub Enterprise Server repositories must be linked
    and unarchived. GitLab projects require a browser session with the caller's own GitLab grant to read
    a project the connected group still selects. The list includes every status unless `status` filters
    them. Organization learnings come first, then repository learnings by repository ID. The unique
    normalized sentence key orders learnings within each scope. Use `next_cursor` with the same
    repository and status filters to continue. When `reviews_read_review_md` is false, approval can
    still open a GitHub pull request or GitLab merge request to update `REVIEW.md`, but reviews ignore
    the file.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): Continue with the previous page's next_cursor and the same
            repository and status filters.
        limit (int | None | Unset): Proposals per page, from 1 to 100. Defaults to 50.
        repository_id (None | Unset | UUID): List only this repository's proposals.
        status (Literal['proposed'] | None | Unset): List only learnings with this status. Omit it
            to list every status.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LearningPage | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            cursor=cursor,
            limit=limit,
            repository_id=repository_id,
            status=status,
        )
    ).parsed
