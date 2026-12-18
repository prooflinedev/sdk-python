from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.learning_review_md_move import LearningReviewMdMove
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    learning_id: UUID,
    move_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/learnings/{learning_id}/moves/{move_id}".format(
            org_id=quote(str(org_id), safe=""),
            learning_id=quote(str(learning_id), safe=""),
            move_id=quote(str(move_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LearningReviewMdMove | Problem:
    if response.status_code == 200:
        response_200 = LearningReviewMdMove.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[LearningReviewMdMove | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    learning_id: UUID,
    move_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[LearningReviewMdMove | Problem]:
    """Read the status of a learning’s REVIEW.md change

     Returns the recorded status of the change to `REVIEW.md`. When available, `pull_request_url` links
    to the GitHub pull request or GitLab merge request identified by `source_provider`. Reading the
    status requires current repository read access and a grant that includes the repository. For GitLab,
    the caller needs a browser session with their own GitLab grant to read the selected project. Reading
    the status never repeats the decision or opens another request.

    Args:
        org_id (UUID):
        learning_id (UUID):
        move_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LearningReviewMdMove | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        learning_id=learning_id,
        move_id=move_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    learning_id: UUID,
    move_id: UUID,
    *,
    client: AuthenticatedClient,
) -> LearningReviewMdMove | Problem | None:
    """Read the status of a learning’s REVIEW.md change

     Returns the recorded status of the change to `REVIEW.md`. When available, `pull_request_url` links
    to the GitHub pull request or GitLab merge request identified by `source_provider`. Reading the
    status requires current repository read access and a grant that includes the repository. For GitLab,
    the caller needs a browser session with their own GitLab grant to read the selected project. Reading
    the status never repeats the decision or opens another request.

    Args:
        org_id (UUID):
        learning_id (UUID):
        move_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LearningReviewMdMove | Problem
    """

    return sync_detailed(
        org_id=org_id,
        learning_id=learning_id,
        move_id=move_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    learning_id: UUID,
    move_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[LearningReviewMdMove | Problem]:
    """Read the status of a learning’s REVIEW.md change

     Returns the recorded status of the change to `REVIEW.md`. When available, `pull_request_url` links
    to the GitHub pull request or GitLab merge request identified by `source_provider`. Reading the
    status requires current repository read access and a grant that includes the repository. For GitLab,
    the caller needs a browser session with their own GitLab grant to read the selected project. Reading
    the status never repeats the decision or opens another request.

    Args:
        org_id (UUID):
        learning_id (UUID):
        move_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LearningReviewMdMove | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        learning_id=learning_id,
        move_id=move_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    learning_id: UUID,
    move_id: UUID,
    *,
    client: AuthenticatedClient,
) -> LearningReviewMdMove | Problem | None:
    """Read the status of a learning’s REVIEW.md change

     Returns the recorded status of the change to `REVIEW.md`. When available, `pull_request_url` links
    to the GitHub pull request or GitLab merge request identified by `source_provider`. Reading the
    status requires current repository read access and a grant that includes the repository. For GitLab,
    the caller needs a browser session with their own GitLab grant to read the selected project. Reading
    the status never repeats the decision or opens another request.

    Args:
        org_id (UUID):
        learning_id (UUID):
        move_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LearningReviewMdMove | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            learning_id=learning_id,
            move_id=move_id,
            client=client,
        )
    ).parsed
