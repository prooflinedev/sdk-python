from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.recheck_request import RecheckRequest
from ...models.recheck_result import RecheckResult
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: RecheckRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/rechecks".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RecheckResult:
    if response.status_code == 200:
        response_200 = RecheckResult.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RecheckResult]:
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
    body: RecheckRequest,
) -> Response[Problem | RecheckResult]:
    """Re-check a finding or a fix

     Checks a finding or a fix pull request again and returns one result linked to the record that
    decides it. A finding takes the full `commit_sha` its fix was pushed as, which must be the pull or
    merge request's live head; the review of that head re-checks it, and a push of the same head
    converges on the same review. A fix is re-checked at its pull request's projected head, through the
    same admission as a push, so a repeated request returns the same attempt; a request never retries a
    decided attempt. `outcome` is `pending`, `found`, `not_found` (no counterexample, which does not
    establish safety) or `not_established` with its `reason`. Finding and fix re-checks require
    admission to the Fixes private beta; without it, an otherwise authorized caller gets 403 with
    problem code `private_beta_required` (an organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, and choose Request access for Fixes). Finding and fix requests also require
    `reviews:request` and GitHub write access, or the Developer role or higher on the GitLab project.
    Evidence re-checks are independent of the Fixes private beta and require a qualifying console
    session with permission to manage cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        body (RecheckRequest): A request to check a finding, a fix or an evidence record again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RecheckResult]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecheckRequest,
) -> Problem | RecheckResult | None:
    """Re-check a finding or a fix

     Checks a finding or a fix pull request again and returns one result linked to the record that
    decides it. A finding takes the full `commit_sha` its fix was pushed as, which must be the pull or
    merge request's live head; the review of that head re-checks it, and a push of the same head
    converges on the same review. A fix is re-checked at its pull request's projected head, through the
    same admission as a push, so a repeated request returns the same attempt; a request never retries a
    decided attempt. `outcome` is `pending`, `found`, `not_found` (no counterexample, which does not
    establish safety) or `not_established` with its `reason`. Finding and fix re-checks require
    admission to the Fixes private beta; without it, an otherwise authorized caller gets 403 with
    problem code `private_beta_required` (an organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, and choose Request access for Fixes). Finding and fix requests also require
    `reviews:request` and GitHub write access, or the Developer role or higher on the GitLab project.
    Evidence re-checks are independent of the Fixes private beta and require a qualifying console
    session with permission to manage cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        body (RecheckRequest): A request to check a finding, a fix or an evidence record again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RecheckResult
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecheckRequest,
) -> Response[Problem | RecheckResult]:
    """Re-check a finding or a fix

     Checks a finding or a fix pull request again and returns one result linked to the record that
    decides it. A finding takes the full `commit_sha` its fix was pushed as, which must be the pull or
    merge request's live head; the review of that head re-checks it, and a push of the same head
    converges on the same review. A fix is re-checked at its pull request's projected head, through the
    same admission as a push, so a repeated request returns the same attempt; a request never retries a
    decided attempt. `outcome` is `pending`, `found`, `not_found` (no counterexample, which does not
    establish safety) or `not_established` with its `reason`. Finding and fix re-checks require
    admission to the Fixes private beta; without it, an otherwise authorized caller gets 403 with
    problem code `private_beta_required` (an organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, and choose Request access for Fixes). Finding and fix requests also require
    `reviews:request` and GitHub write access, or the Developer role or higher on the GitLab project.
    Evidence re-checks are independent of the Fixes private beta and require a qualifying console
    session with permission to manage cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        body (RecheckRequest): A request to check a finding, a fix or an evidence record again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RecheckResult]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecheckRequest,
) -> Problem | RecheckResult | None:
    """Re-check a finding or a fix

     Checks a finding or a fix pull request again and returns one result linked to the record that
    decides it. A finding takes the full `commit_sha` its fix was pushed as, which must be the pull or
    merge request's live head; the review of that head re-checks it, and a push of the same head
    converges on the same review. A fix is re-checked at its pull request's projected head, through the
    same admission as a push, so a repeated request returns the same attempt; a request never retries a
    decided attempt. `outcome` is `pending`, `found`, `not_found` (no counterexample, which does not
    establish safety) or `not_established` with its `reason`. Finding and fix re-checks require
    admission to the Fixes private beta; without it, an otherwise authorized caller gets 403 with
    problem code `private_beta_required` (an organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, and choose Request access for Fixes). Finding and fix requests also require
    `reviews:request` and GitHub write access, or the Developer role or higher on the GitLab project.
    Evidence re-checks are independent of the Fixes private beta and require a qualifying console
    session with permission to manage cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        body (RecheckRequest): A request to check a finding, a fix or an evidence record again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RecheckResult
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
