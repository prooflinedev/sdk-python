from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.found_reviews import FoundReviews
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    head_sha: None | str | Unset = UNSET,
    pull_request_number: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_head_sha: None | str | Unset
    if isinstance(head_sha, Unset):
        json_head_sha = UNSET
    else:
        json_head_sha = head_sha
    params["head_sha"] = json_head_sha

    json_pull_request_number: int | None | Unset
    if isinstance(pull_request_number, Unset):
        json_pull_request_number = UNSET
    else:
        json_pull_request_number = pull_request_number
    params["pull_request_number"] = json_pull_request_number

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/reviews".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> FoundReviews | Problem:
    if response.status_code == 200:
        response_200 = FoundReviews.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[FoundReviews | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    head_sha: None | str | Unset = UNSET,
    pull_request_number: int | None | Unset = UNSET,
) -> Response[FoundReviews | Problem]:
    """Find a repository's reviews

     Returns the newest reviews of one repository, at most 20, each with its console link.
    `pull_request_number` keeps the runs of one pull request, or of one merge request by its IID, and
    `head_sha` the reviews of one full commit SHA. `truncated` says that more reviews match. A
    repository outside the token's access is not found.

    Args:
        org_id (UUID):
        repo_id (UUID):
        head_sha (None | str | Unset): Only reviews of this full commit SHA. A branch name is
            refused.
        pull_request_number (int | None | Unset): Only runs of this pull request number or GitLab
            merge request IID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FoundReviews | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        head_sha=head_sha,
        pull_request_number=pull_request_number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    head_sha: None | str | Unset = UNSET,
    pull_request_number: int | None | Unset = UNSET,
) -> FoundReviews | Problem | None:
    """Find a repository's reviews

     Returns the newest reviews of one repository, at most 20, each with its console link.
    `pull_request_number` keeps the runs of one pull request, or of one merge request by its IID, and
    `head_sha` the reviews of one full commit SHA. `truncated` says that more reviews match. A
    repository outside the token's access is not found.

    Args:
        org_id (UUID):
        repo_id (UUID):
        head_sha (None | str | Unset): Only reviews of this full commit SHA. A branch name is
            refused.
        pull_request_number (int | None | Unset): Only runs of this pull request number or GitLab
            merge request IID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FoundReviews | Problem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        head_sha=head_sha,
        pull_request_number=pull_request_number,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    head_sha: None | str | Unset = UNSET,
    pull_request_number: int | None | Unset = UNSET,
) -> Response[FoundReviews | Problem]:
    """Find a repository's reviews

     Returns the newest reviews of one repository, at most 20, each with its console link.
    `pull_request_number` keeps the runs of one pull request, or of one merge request by its IID, and
    `head_sha` the reviews of one full commit SHA. `truncated` says that more reviews match. A
    repository outside the token's access is not found.

    Args:
        org_id (UUID):
        repo_id (UUID):
        head_sha (None | str | Unset): Only reviews of this full commit SHA. A branch name is
            refused.
        pull_request_number (int | None | Unset): Only runs of this pull request number or GitLab
            merge request IID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FoundReviews | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        head_sha=head_sha,
        pull_request_number=pull_request_number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    head_sha: None | str | Unset = UNSET,
    pull_request_number: int | None | Unset = UNSET,
) -> FoundReviews | Problem | None:
    """Find a repository's reviews

     Returns the newest reviews of one repository, at most 20, each with its console link.
    `pull_request_number` keeps the runs of one pull request, or of one merge request by its IID, and
    `head_sha` the reviews of one full commit SHA. `truncated` says that more reviews match. A
    repository outside the token's access is not found.

    Args:
        org_id (UUID):
        repo_id (UUID):
        head_sha (None | str | Unset): Only reviews of this full commit SHA. A branch name is
            refused.
        pull_request_number (int | None | Unset): Only runs of this pull request number or GitLab
            merge request IID.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FoundReviews | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            head_sha=head_sha,
            pull_request_number=pull_request_number,
        )
    ).parsed
