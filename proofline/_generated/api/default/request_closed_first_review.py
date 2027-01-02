from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.closed_review_started import ClosedReviewStarted
from ...models.problem import Problem
from ...models.run_now_refused import RunNowRefused
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    number: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/pulls/{number}/first-review".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
            number=quote(str(number), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ClosedReviewStarted | Problem | RunNowRefused:
    if response.status_code == 200:
        response_200 = ClosedReviewStarted.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RunNowRefused.from_dict(response.json())

        return response_400

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ClosedReviewStarted | Problem | RunNowRefused]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    repo_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> Response[ClosedReviewStarted | Problem | RunNowRefused]:
    """Start a private first review of a closed change

     Reviews a change `list_closed_review_candidates` lists, at the head and base recorded when it
    closed, or returns the review that head already has, so a repeated request returns the same review.
    The review is private, is never posted to the pull request or merge request, reads the code only and
    checks no environment. It uses the organization's own model and credits. A missing seat, credit or
    model refuses the request with the reason and the fix before any review starts. Requires current
    GitHub write access or the GitLab Developer role or higher.

    Args:
        org_id (UUID):
        repo_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClosedReviewStarted | Problem | RunNowRefused]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        number=number,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> ClosedReviewStarted | Problem | RunNowRefused | None:
    """Start a private first review of a closed change

     Reviews a change `list_closed_review_candidates` lists, at the head and base recorded when it
    closed, or returns the review that head already has, so a repeated request returns the same review.
    The review is private, is never posted to the pull request or merge request, reads the code only and
    checks no environment. It uses the organization's own model and credits. A missing seat, credit or
    model refuses the request with the reason and the fix before any review starts. Requires current
    GitHub write access or the GitLab Developer role or higher.

    Args:
        org_id (UUID):
        repo_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClosedReviewStarted | Problem | RunNowRefused
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        number=number,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> Response[ClosedReviewStarted | Problem | RunNowRefused]:
    """Start a private first review of a closed change

     Reviews a change `list_closed_review_candidates` lists, at the head and base recorded when it
    closed, or returns the review that head already has, so a repeated request returns the same review.
    The review is private, is never posted to the pull request or merge request, reads the code only and
    checks no environment. It uses the organization's own model and credits. A missing seat, credit or
    model refuses the request with the reason and the fix before any review starts. Requires current
    GitHub write access or the GitLab Developer role or higher.

    Args:
        org_id (UUID):
        repo_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClosedReviewStarted | Problem | RunNowRefused]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        number=number,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    number: int,
    *,
    client: AuthenticatedClient,
) -> ClosedReviewStarted | Problem | RunNowRefused | None:
    """Start a private first review of a closed change

     Reviews a change `list_closed_review_candidates` lists, at the head and base recorded when it
    closed, or returns the review that head already has, so a repeated request returns the same review.
    The review is private, is never posted to the pull request or merge request, reads the code only and
    checks no environment. It uses the organization's own model and credits. A missing seat, credit or
    model refuses the request with the reason and the fix before any review starts. Requires current
    GitHub write access or the GitLab Developer role or higher.

    Args:
        org_id (UUID):
        repo_id (UUID):
        number (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClosedReviewStarted | Problem | RunNowRefused
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            number=number,
            client=client,
        )
    ).parsed
