from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.closed_review_candidates import ClosedReviewCandidates
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/closed-first-review-candidates".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ClosedReviewCandidates | Problem:
    if response.status_code == 200:
        response_200 = ClosedReviewCandidates.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ClosedReviewCandidates | Problem]:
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
) -> Response[ClosedReviewCandidates | Problem]:
    """List closed changes for a private first review

     Returns up to five recently closed pull requests or merge requests a private first review can run
    on, newest first, from the repositories the token's holder can read now. The list is empty while an
    open one Proofline can review exists; an open one from a fork, a bot or an author without a seat
    does not empty it. `model_warning` says why no model can review a repository now.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClosedReviewCandidates | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ClosedReviewCandidates | Problem | None:
    """List closed changes for a private first review

     Returns up to five recently closed pull requests or merge requests a private first review can run
    on, newest first, from the repositories the token's holder can read now. The list is empty while an
    open one Proofline can review exists; an open one from a fork, a bot or an author without a seat
    does not empty it. `model_warning` says why no model can review a repository now.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClosedReviewCandidates | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ClosedReviewCandidates | Problem]:
    """List closed changes for a private first review

     Returns up to five recently closed pull requests or merge requests a private first review can run
    on, newest first, from the repositories the token's holder can read now. The list is empty while an
    open one Proofline can review exists; an open one from a fork, a bot or an author without a seat
    does not empty it. `model_warning` says why no model can review a repository now.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ClosedReviewCandidates | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ClosedReviewCandidates | Problem | None:
    """List closed changes for a private first review

     Returns up to five recently closed pull requests or merge requests a private first review can run
    on, newest first, from the repositories the token's holder can read now. The list is empty while an
    open one Proofline can review exists; an open one from a fork, a bot or an author without a seat
    does not empty it. `model_warning` says why no model can review a repository now.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ClosedReviewCandidates | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
