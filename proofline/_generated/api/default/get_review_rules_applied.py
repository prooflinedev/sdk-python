from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.review_rules_applied import ReviewRulesApplied
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    review_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/organizations/{org_id}/reviews/{review_id}/rules-applied".format(
            org_id=quote(str(org_id), safe=""),
            review_id=quote(str(review_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ReviewRulesApplied:
    if response.status_code == 200:
        response_200 = ReviewRulesApplied.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ReviewRulesApplied]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    review_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ReviewRulesApplied]:
    """Get a review's applied rules

     Returns every rule and guideline file the review used or skipped, with its owner, revision and the
    repository file and commit it was read from. For a used guideline file it lists the requirement
    lines the review checked, each a path and line at the file's commit. The Proofline check lists at
    most 20 of them. It names console, document and configuration rules without their text. It names a
    learned rule, including a legacy suppression that held one of the review's findings, by its approved
    text.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewRulesApplied]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        review_id=review_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    review_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ReviewRulesApplied | None:
    """Get a review's applied rules

     Returns every rule and guideline file the review used or skipped, with its owner, revision and the
    repository file and commit it was read from. For a used guideline file it lists the requirement
    lines the review checked, each a path and line at the file's commit. The Proofline check lists at
    most 20 of them. It names console, document and configuration rules without their text. It names a
    learned rule, including a legacy suppression that held one of the review's findings, by its approved
    text.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewRulesApplied
    """

    return sync_detailed(
        org_id=org_id,
        review_id=review_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    review_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ReviewRulesApplied]:
    """Get a review's applied rules

     Returns every rule and guideline file the review used or skipped, with its owner, revision and the
    repository file and commit it was read from. For a used guideline file it lists the requirement
    lines the review checked, each a path and line at the file's commit. The Proofline check lists at
    most 20 of them. It names console, document and configuration rules without their text. It names a
    learned rule, including a legacy suppression that held one of the review's findings, by its approved
    text.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewRulesApplied]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        review_id=review_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    review_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ReviewRulesApplied | None:
    """Get a review's applied rules

     Returns every rule and guideline file the review used or skipped, with its owner, revision and the
    repository file and commit it was read from. For a used guideline file it lists the requirement
    lines the review checked, each a path and line at the file's commit. The Proofline check lists at
    most 20 of them. It names console, document and configuration rules without their text. It names a
    learned rule, including a legacy suppression that held one of the review's findings, by its approved
    text.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewRulesApplied
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            review_id=review_id,
            client=client,
        )
    ).parsed
