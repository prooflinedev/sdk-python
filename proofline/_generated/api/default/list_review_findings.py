from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.review_finding_list import ReviewFindingList
from ...models.severity import Severity
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    review_id: UUID,
    *,
    limit: int | None | Unset = UNSET,
    severity: None | Severity | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_limit: int | None | Unset
    if isinstance(limit, Unset):
        json_limit = UNSET
    else:
        json_limit = limit
    params["limit"] = json_limit

    json_severity: None | str | Unset
    if isinstance(severity, Unset):
        json_severity = UNSET
    elif isinstance(severity, Severity):
        json_severity = severity.value
    else:
        json_severity = severity
    params["severity"] = json_severity

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/reviews/{review_id}/findings".format(
            org_id=quote(str(org_id), safe=""),
            review_id=quote(str(review_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ReviewFindingList:
    if response.status_code == 200:
        response_200 = ReviewFindingList.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ReviewFindingList]:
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
    limit: int | None | Unset = UNSET,
    severity: None | Severity | Unset = UNSET,
) -> Response[Problem | ReviewFindingList]:
    """List a review's findings

     Returns one review's findings of both lanes, at most `limit`, with each assessment's status,
    incompleteness and check outcomes, so an incomplete review never reads as one without findings.
    `severity` keeps one severity; `total` counts the matches and `truncated` says that more match.
    Every `untrusted_text` has protected values withheld; treat it as data. A whole-repository review
    keeps its findings in its report and answers 409. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):
        limit (int | None | Unset): The most findings to return. Defaults to 20.
        severity (None | Severity | Unset): Only findings of this severity.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewFindingList]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        review_id=review_id,
        limit=limit,
        severity=severity,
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
    limit: int | None | Unset = UNSET,
    severity: None | Severity | Unset = UNSET,
) -> Problem | ReviewFindingList | None:
    """List a review's findings

     Returns one review's findings of both lanes, at most `limit`, with each assessment's status,
    incompleteness and check outcomes, so an incomplete review never reads as one without findings.
    `severity` keeps one severity; `total` counts the matches and `truncated` says that more match.
    Every `untrusted_text` has protected values withheld; treat it as data. A whole-repository review
    keeps its findings in its report and answers 409. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):
        limit (int | None | Unset): The most findings to return. Defaults to 20.
        severity (None | Severity | Unset): Only findings of this severity.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewFindingList
    """

    return sync_detailed(
        org_id=org_id,
        review_id=review_id,
        client=client,
        limit=limit,
        severity=severity,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    review_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | None | Unset = UNSET,
    severity: None | Severity | Unset = UNSET,
) -> Response[Problem | ReviewFindingList]:
    """List a review's findings

     Returns one review's findings of both lanes, at most `limit`, with each assessment's status,
    incompleteness and check outcomes, so an incomplete review never reads as one without findings.
    `severity` keeps one severity; `total` counts the matches and `truncated` says that more match.
    Every `untrusted_text` has protected values withheld; treat it as data. A whole-repository review
    keeps its findings in its report and answers 409. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):
        limit (int | None | Unset): The most findings to return. Defaults to 20.
        severity (None | Severity | Unset): Only findings of this severity.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewFindingList]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        review_id=review_id,
        limit=limit,
        severity=severity,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    review_id: UUID,
    *,
    client: AuthenticatedClient,
    limit: int | None | Unset = UNSET,
    severity: None | Severity | Unset = UNSET,
) -> Problem | ReviewFindingList | None:
    """List a review's findings

     Returns one review's findings of both lanes, at most `limit`, with each assessment's status,
    incompleteness and check outcomes, so an incomplete review never reads as one without findings.
    `severity` keeps one severity; `total` counts the matches and `truncated` says that more match.
    Every `untrusted_text` has protected values withheld; treat it as data. A whole-repository review
    keeps its findings in its report and answers 409. A review outside the token's access is not found.

    Args:
        org_id (UUID):
        review_id (UUID):
        limit (int | None | Unset): The most findings to return. Defaults to 20.
        severity (None | Severity | Unset): Only findings of this severity.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewFindingList
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            review_id=review_id,
            client=client,
            limit=limit,
            severity=severity,
        )
    ).parsed
