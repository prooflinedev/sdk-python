from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.record_setup_plan_pull_request import RecordSetupPlanPullRequest
from ...models.setup_plan import SetupPlan
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    plan_id: UUID,
    item_id: UUID,
    *,
    body: RecordSetupPlanPullRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/setup/plans/{plan_id}/items/{item_id}/pull-request".format(
            org_id=quote(str(org_id), safe=""),
            plan_id=quote(str(plan_id), safe=""),
            item_id=quote(str(item_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SetupPlan:
    if response.status_code == 200:
        response_200 = SetupPlan.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SetupPlan]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    plan_id: UUID,
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordSetupPlanPullRequest,
) -> Response[Problem | SetupPlan]:
    """Record a setup plan item's pull request

     Records the address of the pull request, or merge request on GitLab, that carries one item's
    installer. It must be on the organization's own Git host. Sending the current address again changes
    nothing, and a different one replaces it. An address never completes a setup step. Requires an
    administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):
        item_id (UUID):
        body (RecordSetupPlanPullRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupPlan]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        plan_id=plan_id,
        item_id=item_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    plan_id: UUID,
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordSetupPlanPullRequest,
) -> Problem | SetupPlan | None:
    """Record a setup plan item's pull request

     Records the address of the pull request, or merge request on GitLab, that carries one item's
    installer. It must be on the organization's own Git host. Sending the current address again changes
    nothing, and a different one replaces it. An address never completes a setup step. Requires an
    administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):
        item_id (UUID):
        body (RecordSetupPlanPullRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupPlan
    """

    return sync_detailed(
        org_id=org_id,
        plan_id=plan_id,
        item_id=item_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    plan_id: UUID,
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordSetupPlanPullRequest,
) -> Response[Problem | SetupPlan]:
    """Record a setup plan item's pull request

     Records the address of the pull request, or merge request on GitLab, that carries one item's
    installer. It must be on the organization's own Git host. Sending the current address again changes
    nothing, and a different one replaces it. An address never completes a setup step. Requires an
    administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):
        item_id (UUID):
        body (RecordSetupPlanPullRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SetupPlan]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        plan_id=plan_id,
        item_id=item_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    plan_id: UUID,
    item_id: UUID,
    *,
    client: AuthenticatedClient,
    body: RecordSetupPlanPullRequest,
) -> Problem | SetupPlan | None:
    """Record a setup plan item's pull request

     Records the address of the pull request, or merge request on GitLab, that carries one item's
    installer. It must be on the organization's own Git host. Sending the current address again changes
    nothing, and a different one replaces it. An address never completes a setup step. Requires an
    administrator’s setup:write approval for all repositories.

    Args:
        org_id (UUID):
        plan_id (UUID):
        item_id (UUID):
        body (RecordSetupPlanPullRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SetupPlan
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            plan_id=plan_id,
            item_id=item_id,
            client=client,
            body=body,
        )
    ).parsed
