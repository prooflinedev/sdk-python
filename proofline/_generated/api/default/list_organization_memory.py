from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.memory_tree import MemoryTree
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_repository_id: None | str | Unset
    if isinstance(repository_id, Unset):
        json_repository_id = UNSET
    elif isinstance(repository_id, UUID):
        json_repository_id = str(repository_id)
    else:
        json_repository_id = repository_id
    params["repository_id"] = json_repository_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/memory/tree".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> MemoryTree | Problem:
    if response.status_code == 200:
        response_200 = MemoryTree.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[MemoryTree | Problem]:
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
    repository_id: None | Unset | UUID = UNSET,
) -> Response[MemoryTree | Problem]:
    """List the organization's memory entries

     Lists one page of the policy, decision, Kian runtime and observation entries the signed-in person
    can read in the organization's versioned memory, at one committed snapshot. A decision carries the
    opening words of the finding it answers when its file records them. Proofline checks each repository
    and environment against the person's current source grants. A CLI sign-in omits projects that
    require a source grant from a browser session. Supply repository_id to list one repository. Pass
    next_cursor as cursor to continue the same snapshot. Organization, CI job and service account tokens
    are refused. The organization must have access to the Memory private beta. Without access, an
    otherwise authorized request returns HTTP 403 with `private_beta_required`. An organization
    administrator can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the page before this one.
        repository_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemoryTree | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        repository_id=repository_id,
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
    repository_id: None | Unset | UUID = UNSET,
) -> MemoryTree | Problem | None:
    """List the organization's memory entries

     Lists one page of the policy, decision, Kian runtime and observation entries the signed-in person
    can read in the organization's versioned memory, at one committed snapshot. A decision carries the
    opening words of the finding it answers when its file records them. Proofline checks each repository
    and environment against the person's current source grants. A CLI sign-in omits projects that
    require a source grant from a browser session. Supply repository_id to list one repository. Pass
    next_cursor as cursor to continue the same snapshot. Organization, CI job and service account tokens
    are refused. The organization must have access to the Memory private beta. Without access, an
    otherwise authorized request returns HTTP 403 with `private_beta_required`. An organization
    administrator can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the page before this one.
        repository_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemoryTree | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        cursor=cursor,
        repository_id=repository_id,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> Response[MemoryTree | Problem]:
    """List the organization's memory entries

     Lists one page of the policy, decision, Kian runtime and observation entries the signed-in person
    can read in the organization's versioned memory, at one committed snapshot. A decision carries the
    opening words of the finding it answers when its file records them. Proofline checks each repository
    and environment against the person's current source grants. A CLI sign-in omits projects that
    require a source grant from a browser session. Supply repository_id to list one repository. Pass
    next_cursor as cursor to continue the same snapshot. Organization, CI job and service account tokens
    are refused. The organization must have access to the Memory private beta. Without access, an
    otherwise authorized request returns HTTP 403 with `private_beta_required`. An organization
    administrator can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the page before this one.
        repository_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[MemoryTree | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        repository_id=repository_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    repository_id: None | Unset | UUID = UNSET,
) -> MemoryTree | Problem | None:
    """List the organization's memory entries

     Lists one page of the policy, decision, Kian runtime and observation entries the signed-in person
    can read in the organization's versioned memory, at one committed snapshot. A decision carries the
    opening words of the finding it answers when its file records them. Proofline checks each repository
    and environment against the person's current source grants. A CLI sign-in omits projects that
    require a source grant from a browser session. Supply repository_id to list one repository. Pass
    next_cursor as cursor to continue the same snapshot. Organization, CI job and service account tokens
    are refused. The organization must have access to the Memory private beta. Without access, an
    otherwise authorized request returns HTTP 403 with `private_beta_required`. An organization
    administrator can open Settings → Workspace → General & Notifications → Private beta, select Show
    features in private beta if the list is collapsed, then select Request access for Memory.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The `next_cursor` of the page before this one.
        repository_id (None | Unset | UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        MemoryTree | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            cursor=cursor,
            repository_id=repository_id,
        )
    ).parsed
