from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.repository_configuration_overrides import RepositoryConfigurationOverrides
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    cursor: None | str | Unset = UNSET,
    key: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_cursor: None | str | Unset
    if isinstance(cursor, Unset):
        json_cursor = UNSET
    else:
        json_cursor = cursor
    params["cursor"] = json_cursor

    json_key: None | str | Unset
    if isinstance(key, Unset):
        json_key = UNSET
    else:
        json_key = key
    params["key"] = json_key

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/config/overrides".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RepositoryConfigurationOverrides:
    if response.status_code == 200:
        response_200 = RepositoryConfigurationOverrides.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RepositoryConfigurationOverrides]:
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
    key: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[Problem | RepositoryConfigurationOverrides]:
    """List repositories that override organization settings

     Checks up to 25 candidate repositories per page against the caller's current repository permissions
    on the source provider (GitHub or GitLab). Each group gives a count for this page and up to five
    visible examples. Groups cover each overridden organization setting, `agent_review_policy` when the
    repository policy differs from the default (OFF for AGENT_AUTHORED and UNDETERMINED), and
    `premerge_checks` when the repository has at least one active pre-merge check in its settings or
    recorded file. Supply `key` to list matching repositories and whether each override comes from the
    API or the recorded file. Follow `next_cursor` even on an empty page. Add counts across pages and
    report the total after the final page. Each request reads current settings and permissions.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The preceding page’s next_cursor for the same organization
            and key.
        key (None | str | Unset): Return the repositories overriding this organization key, whose
             agent_review_policy differs from the default, or with `premerge_checks`
             those with an active pre-merge check of their own.
        limit (int | None | Unset): Candidate repositories to visit on this page, from 1 to 25.
            Defaults to 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryConfigurationOverrides]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        key=key,
        limit=limit,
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
    key: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Problem | RepositoryConfigurationOverrides | None:
    """List repositories that override organization settings

     Checks up to 25 candidate repositories per page against the caller's current repository permissions
    on the source provider (GitHub or GitLab). Each group gives a count for this page and up to five
    visible examples. Groups cover each overridden organization setting, `agent_review_policy` when the
    repository policy differs from the default (OFF for AGENT_AUTHORED and UNDETERMINED), and
    `premerge_checks` when the repository has at least one active pre-merge check in its settings or
    recorded file. Supply `key` to list matching repositories and whether each override comes from the
    API or the recorded file. Follow `next_cursor` even on an empty page. Add counts across pages and
    report the total after the final page. Each request reads current settings and permissions.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The preceding page’s next_cursor for the same organization
            and key.
        key (None | str | Unset): Return the repositories overriding this organization key, whose
             agent_review_policy differs from the default, or with `premerge_checks`
             those with an active pre-merge check of their own.
        limit (int | None | Unset): Candidate repositories to visit on this page, from 1 to 25.
            Defaults to 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryConfigurationOverrides
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        cursor=cursor,
        key=key,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    key: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Response[Problem | RepositoryConfigurationOverrides]:
    """List repositories that override organization settings

     Checks up to 25 candidate repositories per page against the caller's current repository permissions
    on the source provider (GitHub or GitLab). Each group gives a count for this page and up to five
    visible examples. Groups cover each overridden organization setting, `agent_review_policy` when the
    repository policy differs from the default (OFF for AGENT_AUTHORED and UNDETERMINED), and
    `premerge_checks` when the repository has at least one active pre-merge check in its settings or
    recorded file. Supply `key` to list matching repositories and whether each override comes from the
    API or the recorded file. Follow `next_cursor` even on an empty page. Add counts across pages and
    report the total after the final page. Each request reads current settings and permissions.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The preceding page’s next_cursor for the same organization
            and key.
        key (None | str | Unset): Return the repositories overriding this organization key, whose
             agent_review_policy differs from the default, or with `premerge_checks`
             those with an active pre-merge check of their own.
        limit (int | None | Unset): Candidate repositories to visit on this page, from 1 to 25.
            Defaults to 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RepositoryConfigurationOverrides]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        cursor=cursor,
        key=key,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    cursor: None | str | Unset = UNSET,
    key: None | str | Unset = UNSET,
    limit: int | None | Unset = UNSET,
) -> Problem | RepositoryConfigurationOverrides | None:
    """List repositories that override organization settings

     Checks up to 25 candidate repositories per page against the caller's current repository permissions
    on the source provider (GitHub or GitLab). Each group gives a count for this page and up to five
    visible examples. Groups cover each overridden organization setting, `agent_review_policy` when the
    repository policy differs from the default (OFF for AGENT_AUTHORED and UNDETERMINED), and
    `premerge_checks` when the repository has at least one active pre-merge check in its settings or
    recorded file. Supply `key` to list matching repositories and whether each override comes from the
    API or the recorded file. Follow `next_cursor` even on an empty page. Add counts across pages and
    report the total after the final page. Each request reads current settings and permissions.

    Args:
        org_id (UUID):
        cursor (None | str | Unset): The preceding page’s next_cursor for the same organization
            and key.
        key (None | str | Unset): Return the repositories overriding this organization key, whose
             agent_review_policy differs from the default, or with `premerge_checks`
             those with an active pre-merge check of their own.
        limit (int | None | Unset): Candidate repositories to visit on this page, from 1 to 25.
            Defaults to 25.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RepositoryConfigurationOverrides
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            cursor=cursor,
            key=key,
            limit=limit,
        )
    ).parsed
