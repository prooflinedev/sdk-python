from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.run_now_refused import RunNowRefused
from ...models.scan_request_body import ScanRequestBody
from ...models.scan_response import ScanResponse
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: ScanRequestBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/organizations/{org_id}/repositories/{repo_id}/scans".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RunNowRefused | ScanResponse:
    if response.status_code == 200:
        response_200 = ScanResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = RunNowRefused.from_dict(response.json())

        return response_400

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RunNowRefused | ScanResponse]:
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
    body: ScanRequestBody,
) -> Response[Problem | RunNowRefused | ScanResponse]:
    """Request a whole-repository review of a revision

     Reviews the whole repository at one commit, resolved once from `ref` or named by `commit_sha`, and
    records that resolution. Starting a new whole-repository review requires admission to the Scheduled
    scans private beta, including an on-demand run that supplies a single `commit_sha`; ordinary pull
    request, merge request and patch change reviews are generally available and separate. Without
    admission, an otherwise eligible caller gets HTTP 403 with the problem code `private_beta_required`,
    distinct from a disabled on-demand budget, repository access failures or replaying a matching
    request. An administrator of the organization can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    choose Request access for Scheduled scans. GitHub requires current repository write access. On
    GitLab, the connected root group's Owner must have project read access and name the default branch
    as `ref`. The organization's on-demand limit caps `budget_credits`. A limit of 0 turns on-demand
    reviews off separately from beta admission. Sending the same `request_id` again returns the first
    recorded resolution rather than starting a new review. Results remain in Proofline and are never
    posted to the source host.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScanRequestBody): One request for a whole-repository review of a ref or an exact
            commit.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunNowRefused | ScanResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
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
    body: ScanRequestBody,
) -> Problem | RunNowRefused | ScanResponse | None:
    """Request a whole-repository review of a revision

     Reviews the whole repository at one commit, resolved once from `ref` or named by `commit_sha`, and
    records that resolution. Starting a new whole-repository review requires admission to the Scheduled
    scans private beta, including an on-demand run that supplies a single `commit_sha`; ordinary pull
    request, merge request and patch change reviews are generally available and separate. Without
    admission, an otherwise eligible caller gets HTTP 403 with the problem code `private_beta_required`,
    distinct from a disabled on-demand budget, repository access failures or replaying a matching
    request. An administrator of the organization can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    choose Request access for Scheduled scans. GitHub requires current repository write access. On
    GitLab, the connected root group's Owner must have project read access and name the default branch
    as `ref`. The organization's on-demand limit caps `budget_credits`. A limit of 0 turns on-demand
    reviews off separately from beta admission. Sending the same `request_id` again returns the first
    recorded resolution rather than starting a new review. Results remain in Proofline and are never
    posted to the source host.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScanRequestBody): One request for a whole-repository review of a ref or an exact
            commit.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunNowRefused | ScanResponse
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ScanRequestBody,
) -> Response[Problem | RunNowRefused | ScanResponse]:
    """Request a whole-repository review of a revision

     Reviews the whole repository at one commit, resolved once from `ref` or named by `commit_sha`, and
    records that resolution. Starting a new whole-repository review requires admission to the Scheduled
    scans private beta, including an on-demand run that supplies a single `commit_sha`; ordinary pull
    request, merge request and patch change reviews are generally available and separate. Without
    admission, an otherwise eligible caller gets HTTP 403 with the problem code `private_beta_required`,
    distinct from a disabled on-demand budget, repository access failures or replaying a matching
    request. An administrator of the organization can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    choose Request access for Scheduled scans. GitHub requires current repository write access. On
    GitLab, the connected root group's Owner must have project read access and name the default branch
    as `ref`. The organization's on-demand limit caps `budget_credits`. A limit of 0 turns on-demand
    reviews off separately from beta admission. Sending the same `request_id` again returns the first
    recorded resolution rather than starting a new review. Results remain in Proofline and are never
    posted to the source host.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScanRequestBody): One request for a whole-repository review of a ref or an exact
            commit.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RunNowRefused | ScanResponse]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ScanRequestBody,
) -> Problem | RunNowRefused | ScanResponse | None:
    """Request a whole-repository review of a revision

     Reviews the whole repository at one commit, resolved once from `ref` or named by `commit_sha`, and
    records that resolution. Starting a new whole-repository review requires admission to the Scheduled
    scans private beta, including an on-demand run that supplies a single `commit_sha`; ordinary pull
    request, merge request and patch change reviews are generally available and separate. Without
    admission, an otherwise eligible caller gets HTTP 403 with the problem code `private_beta_required`,
    distinct from a disabled on-demand budget, repository access failures or replaying a matching
    request. An administrator of the organization can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    choose Request access for Scheduled scans. GitHub requires current repository write access. On
    GitLab, the connected root group's Owner must have project read access and name the default branch
    as `ref`. The organization's on-demand limit caps `budget_credits`. A limit of 0 turns on-demand
    reviews off separately from beta admission. Sending the same `request_id` again returns the first
    recorded resolution rather than starting a new review. Results remain in Proofline and are never
    posted to the source host.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScanRequestBody): One request for a whole-repository review of a ref or an exact
            commit.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RunNowRefused | ScanResponse
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
