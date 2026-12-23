from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.review_status_read import ReviewStatusRead
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    review_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/reviews/{review_id}/status".format(
            org_id=quote(str(org_id), safe=""),
            review_id=quote(str(review_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ReviewStatusRead:
    if response.status_code == 200:
        response_200 = ReviewStatusRead.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ReviewStatusRead]:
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
) -> Response[Problem | ReviewStatusRead]:
    """Get a review's status

     Returns one review's status, the exact commits and other subjects it reviewed, and each environment
    assessment with its status, incompleteness and check outcomes, without finding text. A pull request
    review also lists the deploys that shipped it, as deploy history, when the token reaches every
    repository. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewStatusRead]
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
) -> Problem | ReviewStatusRead | None:
    """Get a review's status

     Returns one review's status, the exact commits and other subjects it reviewed, and each environment
    assessment with its status, incompleteness and check outcomes, without finding text. A pull request
    review also lists the deploys that shipped it, as deploy history, when the token reaches every
    repository. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewStatusRead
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
) -> Response[Problem | ReviewStatusRead]:
    """Get a review's status

     Returns one review's status, the exact commits and other subjects it reviewed, and each environment
    assessment with its status, incompleteness and check outcomes, without finding text. A pull request
    review also lists the deploys that shipped it, as deploy history, when the token reaches every
    repository. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewStatusRead]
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
) -> Problem | ReviewStatusRead | None:
    """Get a review's status

     Returns one review's status, the exact commits and other subjects it reviewed, and each environment
    assessment with its status, incompleteness and check outcomes, without finding text. A pull request
    review also lists the deploys that shipped it, as deploy history, when the token reaches every
    repository. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewStatusRead
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            review_id=review_id,
            client=client,
        )
    ).parsed
