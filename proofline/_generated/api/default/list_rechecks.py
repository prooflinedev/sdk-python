from http import HTTPStatus
from typing import Any, Literal
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.recheck_list import RecheckList
from ...types import UNSET, Response


def _get_kwargs(
    org_id: UUID,
    *,
    id: UUID,
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_id = str(id)
    params["id"] = json_id

    json_subject: Literal["evidence"] | Literal["finding"] | Literal["fix"]
    json_subject = subject
    params["subject"] = json_subject

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/rechecks".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RecheckList:
    if response.status_code == 200:
        response_200 = RecheckList.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RecheckList]:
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
    id: UUID,
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
) -> Response[Problem | RecheckList]:
    """List the re-checks of a finding or a fix

     Returns at most 20 re-checks of one finding or fix pull request, newest first, whether a push or a
    request started them, each with its commit, outcome, reason and deciding record. Reads only. Listing
    finding or fix re-checks requires admission to the Fixes private beta; without it, an otherwise
    authorized caller gets 403 with problem code `private_beta_required` (an organization administrator
    can open Settings → Workspace → General & Notifications → Private beta, select Show features in
    private beta if the list is collapsed, and choose Request access for Fixes). Finding and fix reads
    also require `reviews:read` and read access to the repository. Evidence re-checks are independent of
    the Fixes private beta and are read from a qualifying console session with permission to manage
    cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        id (UUID): The finding ID, fix application ID or evidence re-check ID. For a fix,
             supply the application UUID. Proofline looks up the GitHub pull request
             number or GitLab merge request IID from that application.
        subject (Literal['evidence'] | Literal['finding'] | Literal['fix']): What a re-check
            checks again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RecheckList]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        id=id,
        subject=subject,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    id: UUID,
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
) -> Problem | RecheckList | None:
    """List the re-checks of a finding or a fix

     Returns at most 20 re-checks of one finding or fix pull request, newest first, whether a push or a
    request started them, each with its commit, outcome, reason and deciding record. Reads only. Listing
    finding or fix re-checks requires admission to the Fixes private beta; without it, an otherwise
    authorized caller gets 403 with problem code `private_beta_required` (an organization administrator
    can open Settings → Workspace → General & Notifications → Private beta, select Show features in
    private beta if the list is collapsed, and choose Request access for Fixes). Finding and fix reads
    also require `reviews:read` and read access to the repository. Evidence re-checks are independent of
    the Fixes private beta and are read from a qualifying console session with permission to manage
    cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        id (UUID): The finding ID, fix application ID or evidence re-check ID. For a fix,
             supply the application UUID. Proofline looks up the GitHub pull request
             number or GitLab merge request IID from that application.
        subject (Literal['evidence'] | Literal['finding'] | Literal['fix']): What a re-check
            checks again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RecheckList
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        id=id,
        subject=subject,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    id: UUID,
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
) -> Response[Problem | RecheckList]:
    """List the re-checks of a finding or a fix

     Returns at most 20 re-checks of one finding or fix pull request, newest first, whether a push or a
    request started them, each with its commit, outcome, reason and deciding record. Reads only. Listing
    finding or fix re-checks requires admission to the Fixes private beta; without it, an otherwise
    authorized caller gets 403 with problem code `private_beta_required` (an organization administrator
    can open Settings → Workspace → General & Notifications → Private beta, select Show features in
    private beta if the list is collapsed, and choose Request access for Fixes). Finding and fix reads
    also require `reviews:read` and read access to the repository. Evidence re-checks are independent of
    the Fixes private beta and are read from a qualifying console session with permission to manage
    cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        id (UUID): The finding ID, fix application ID or evidence re-check ID. For a fix,
             supply the application UUID. Proofline looks up the GitHub pull request
             number or GitLab merge request IID from that application.
        subject (Literal['evidence'] | Literal['finding'] | Literal['fix']): What a re-check
            checks again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RecheckList]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        id=id,
        subject=subject,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    id: UUID,
    subject: Literal["evidence"] | Literal["finding"] | Literal["fix"],
) -> Problem | RecheckList | None:
    """List the re-checks of a finding or a fix

     Returns at most 20 re-checks of one finding or fix pull request, newest first, whether a push or a
    request started them, each with its commit, outcome, reason and deciding record. Reads only. Listing
    finding or fix re-checks requires admission to the Fixes private beta; without it, an otherwise
    authorized caller gets 403 with problem code `private_beta_required` (an organization administrator
    can open Settings → Workspace → General & Notifications → Private beta, select Show features in
    private beta if the list is collapsed, and choose Request access for Fixes). Finding and fix reads
    also require `reviews:read` and read access to the repository. Evidence re-checks are independent of
    the Fixes private beta and are read from a qualifying console session with permission to manage
    cloud trust; an API token gets 403.

    Args:
        org_id (UUID):
        id (UUID): The finding ID, fix application ID or evidence re-check ID. For a fix,
             supply the application UUID. Proofline looks up the GitHub pull request
             number or GitLab merge request IID from that application.
        subject (Literal['evidence'] | Literal['finding'] | Literal['fix']): What a re-check
            checks again.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RecheckList
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            id=id,
            subject=subject,
        )
    ).parsed
