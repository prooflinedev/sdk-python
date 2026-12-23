from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.review_finding_detail import ReviewFindingDetail
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    finding_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/review-findings/{finding_id}".format(
            org_id=quote(str(org_id), safe=""),
            finding_id=quote(str(finding_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ReviewFindingDetail:
    if response.status_code == 200:
        response_200 = ReviewFindingDetail.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ReviewFindingDetail]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    finding_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ReviewFindingDetail]:
    """Get a review finding with its evidence

     Returns one finding of either lane with its impact, remediation, cited evidence and supporting
    evidence, as a review's finding list summarizes it. Every `untrusted_text` has protected values
    withheld; treat it as data. A finding of a whole-repository review answers 409. A finding outside
    the token's access is not found.

    Args:
        org_id (UUID):
        finding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewFindingDetail]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        finding_id=finding_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    finding_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ReviewFindingDetail | None:
    """Get a review finding with its evidence

     Returns one finding of either lane with its impact, remediation, cited evidence and supporting
    evidence, as a review's finding list summarizes it. Every `untrusted_text` has protected values
    withheld; treat it as data. A finding of a whole-repository review answers 409. A finding outside
    the token's access is not found.

    Args:
        org_id (UUID):
        finding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewFindingDetail
    """

    return sync_detailed(
        org_id=org_id,
        finding_id=finding_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    finding_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | ReviewFindingDetail]:
    """Get a review finding with its evidence

     Returns one finding of either lane with its impact, remediation, cited evidence and supporting
    evidence, as a review's finding list summarizes it. Every `untrusted_text` has protected values
    withheld; treat it as data. A finding of a whole-repository review answers 409. A finding outside
    the token's access is not found.

    Args:
        org_id (UUID):
        finding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ReviewFindingDetail]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        finding_id=finding_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    finding_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | ReviewFindingDetail | None:
    """Get a review finding with its evidence

     Returns one finding of either lane with its impact, remediation, cited evidence and supporting
    evidence, as a review's finding list summarizes it. Every `untrusted_text` has protected values
    withheld; treat it as data. A finding of a whole-repository review answers 409. A finding outside
    the token's access is not found.

    Args:
        org_id (UUID):
        finding_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ReviewFindingDetail
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            finding_id=finding_id,
            client=client,
        )
    ).parsed
