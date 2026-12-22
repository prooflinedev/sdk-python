from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.memory_file_view import MemoryFileView
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    change_sha: None | str | Unset = UNSET,
    history_cursor: None | str | Unset = UNSET,
    path: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_change_sha: None | str | Unset
    if isinstance(change_sha, Unset):
        json_change_sha = UNSET
    else:
        json_change_sha = change_sha
    params["change_sha"] = json_change_sha

    json_history_cursor: None | str | Unset
    if isinstance(history_cursor, Unset):
        json_history_cursor = UNSET
    else:
        json_history_cursor = history_cursor
    params["history_cursor"] = json_history_cursor

    params["path"] = path

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/memory/file".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MemoryFileView | Problem:
    if response.status_code == 200:
        response_200 = MemoryFileView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MemoryFileView | Problem]:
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
    change_sha: None | str | Unset = UNSET,
    history_cursor: None | str | Unset = UNSET,
    path: str,
) -> Response[MemoryFileView | Problem]:
    """Read one organization memory file

     Returns one memory file the signed-in person can read, with the commits that changed it. Supply
    change_sha from the history to read that revision's diff, with history_cursor set to the page's
    history_position, or pass next_history_cursor to page through older history. Says whether the file
    is a retired policy. Organization, CI job and service account tokens are refused. The organization
    must have access to the Memory private beta. Without access, an otherwise authorized request returns
    HTTP 403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        change_sha (None | str | Unset):
        history_cursor (None | str | Unset): A `history_position` or `next_history_cursor` from an
            earlier response. The read
             then answers from that snapshot and page.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemoryFileView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        change_sha=change_sha,
        history_cursor=history_cursor,
        path=path,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    change_sha: None | str | Unset = UNSET,
    history_cursor: None | str | Unset = UNSET,
    path: str,
) -> MemoryFileView | Problem | None:
    """Read one organization memory file

     Returns one memory file the signed-in person can read, with the commits that changed it. Supply
    change_sha from the history to read that revision's diff, with history_cursor set to the page's
    history_position, or pass next_history_cursor to page through older history. Says whether the file
    is a retired policy. Organization, CI job and service account tokens are refused. The organization
    must have access to the Memory private beta. Without access, an otherwise authorized request returns
    HTTP 403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        change_sha (None | str | Unset):
        history_cursor (None | str | Unset): A `history_position` or `next_history_cursor` from an
            earlier response. The read
             then answers from that snapshot and page.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemoryFileView | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        change_sha=change_sha,
        history_cursor=history_cursor,
        path=path,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    change_sha: None | str | Unset = UNSET,
    history_cursor: None | str | Unset = UNSET,
    path: str,
) -> Response[MemoryFileView | Problem]:
    """Read one organization memory file

     Returns one memory file the signed-in person can read, with the commits that changed it. Supply
    change_sha from the history to read that revision's diff, with history_cursor set to the page's
    history_position, or pass next_history_cursor to page through older history. Says whether the file
    is a retired policy. Organization, CI job and service account tokens are refused. The organization
    must have access to the Memory private beta. Without access, an otherwise authorized request returns
    HTTP 403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        change_sha (None | str | Unset):
        history_cursor (None | str | Unset): A `history_position` or `next_history_cursor` from an
            earlier response. The read
             then answers from that snapshot and page.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemoryFileView | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        change_sha=change_sha,
        history_cursor=history_cursor,
        path=path,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    change_sha: None | str | Unset = UNSET,
    history_cursor: None | str | Unset = UNSET,
    path: str,
) -> MemoryFileView | Problem | None:
    """Read one organization memory file

     Returns one memory file the signed-in person can read, with the commits that changed it. Supply
    change_sha from the history to read that revision's diff, with history_cursor set to the page's
    history_position, or pass next_history_cursor to page through older history. Says whether the file
    is a retired policy. Organization, CI job and service account tokens are refused. The organization
    must have access to the Memory private beta. Without access, an otherwise authorized request returns
    HTTP 403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        change_sha (None | str | Unset):
        history_cursor (None | str | Unset): A `history_position` or `next_history_cursor` from an
            earlier response. The read
             then answers from that snapshot and page.
        path (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemoryFileView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            change_sha=change_sha,
            history_cursor=history_cursor,
            path=path,
        )
    ).parsed
