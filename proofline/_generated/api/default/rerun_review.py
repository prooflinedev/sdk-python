from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.rerun_response import RerunResponse
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    review_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{org_id}/reviews/{review_id}/rerun".format(
            org_id=quote(str(org_id), safe=""),
            review_id=quote(str(review_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RerunResponse:
    if response.status_code == 200:
        response_200 = RerunResponse.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RerunResponse]:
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
) -> Response[Problem | RerunResponse]:
    """Rerun a review

     Creates a new run of the review's original immutable code subject, or returns the run that already
    answers the request, and leaves earlier runs unchanged. Local patch, commit, named-file, merge-group
    and deployment reviews and whole-repository reviews are not rerun and return 400. GitHub requires
    current write access to the repository. GitLab requires the Developer role or higher on the primary
    project and access to every companion project, for the browser session's GitLab grant or for the
    GitLab account a token's holder signs in with; the merge request must be open at the reviewed
    revision. A service account needs a WRITE grant on the primary project and a grant on every
    companion project. A rerun by an organization token or a service account stays withheld. A request
    made while a run of the same change is pending or running returns that run and starts nothing. A
    repeated request returns the requester's completed rerun for ten minutes after that rerun started; a
    run that ended without a result can be rerun at once. One requester can start five reruns and `FULL`
    reviews of one commit in 24 hours; a further one gets 429, whose `Retry-After` says when the next
    can start. No token can stop the run: a person with write access stops it in the console.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RerunResponse]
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
) -> Problem | RerunResponse | None:
    """Rerun a review

     Creates a new run of the review's original immutable code subject, or returns the run that already
    answers the request, and leaves earlier runs unchanged. Local patch, commit, named-file, merge-group
    and deployment reviews and whole-repository reviews are not rerun and return 400. GitHub requires
    current write access to the repository. GitLab requires the Developer role or higher on the primary
    project and access to every companion project, for the browser session's GitLab grant or for the
    GitLab account a token's holder signs in with; the merge request must be open at the reviewed
    revision. A service account needs a WRITE grant on the primary project and a grant on every
    companion project. A rerun by an organization token or a service account stays withheld. A request
    made while a run of the same change is pending or running returns that run and starts nothing. A
    repeated request returns the requester's completed rerun for ten minutes after that rerun started; a
    run that ended without a result can be rerun at once. One requester can start five reruns and `FULL`
    reviews of one commit in 24 hours; a further one gets 429, whose `Retry-After` says when the next
    can start. No token can stop the run: a person with write access stops it in the console.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RerunResponse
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
) -> Response[Problem | RerunResponse]:
    """Rerun a review

     Creates a new run of the review's original immutable code subject, or returns the run that already
    answers the request, and leaves earlier runs unchanged. Local patch, commit, named-file, merge-group
    and deployment reviews and whole-repository reviews are not rerun and return 400. GitHub requires
    current write access to the repository. GitLab requires the Developer role or higher on the primary
    project and access to every companion project, for the browser session's GitLab grant or for the
    GitLab account a token's holder signs in with; the merge request must be open at the reviewed
    revision. A service account needs a WRITE grant on the primary project and a grant on every
    companion project. A rerun by an organization token or a service account stays withheld. A request
    made while a run of the same change is pending or running returns that run and starts nothing. A
    repeated request returns the requester's completed rerun for ten minutes after that rerun started; a
    run that ended without a result can be rerun at once. One requester can start five reruns and `FULL`
    reviews of one commit in 24 hours; a further one gets 429, whose `Retry-After` says when the next
    can start. No token can stop the run: a person with write access stops it in the console.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RerunResponse]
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
) -> Problem | RerunResponse | None:
    """Rerun a review

     Creates a new run of the review's original immutable code subject, or returns the run that already
    answers the request, and leaves earlier runs unchanged. Local patch, commit, named-file, merge-group
    and deployment reviews and whole-repository reviews are not rerun and return 400. GitHub requires
    current write access to the repository. GitLab requires the Developer role or higher on the primary
    project and access to every companion project, for the browser session's GitLab grant or for the
    GitLab account a token's holder signs in with; the merge request must be open at the reviewed
    revision. A service account needs a WRITE grant on the primary project and a grant on every
    companion project. A rerun by an organization token or a service account stays withheld. A request
    made while a run of the same change is pending or running returns that run and starts nothing. A
    repeated request returns the requester's completed rerun for ten minutes after that rerun started; a
    run that ended without a result can be rerun at once. One requester can start five reruns and `FULL`
    reviews of one commit in 24 hours; a further one gets 429, whose `Retry-After` says when the next
    can start. No token can stop the run: a person with write access stops it in the console.

    Args:
        org_id (UUID):
        review_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RerunResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            review_id=review_id,
            client=client,
        )
    ).parsed
