from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.audit_cadence_create import AuditCadenceCreate
from ...models.audit_cadence_mutation_view import AuditCadenceMutationView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: AuditCadenceCreate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/audit-cadences".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AuditCadenceMutationView | Problem:
    if response.status_code == 201:
        response_201 = AuditCadenceMutationView.from_dict(response.json())

        return response_201

    if response.status_code == 409:
        response_409 = Problem.from_dict(response.json())

        return response_409

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AuditCadenceMutationView | Problem]:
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
    body: AuditCadenceCreate,
) -> Response[AuditCadenceMutationView | Problem]:
    """Adding a legacy code review schedule is unavailable

     This operation returns `409 Conflict` after the browser session, authorization, and Scheduled scans
    private beta checks pass. Without admission to the Scheduled scans private beta, otherwise
    authorized callers receive HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Scheduled scans. Listing retained
    cadences and deleting a retained legacy schedule (`DELETE /v2/orgs/{org_id}/audit-
    cadences/{cadence_id}`) remain available without Scheduled scans admission.

    To change a repository's schedules, plan a change to `scheduled_reviews` with `POST
    /v2/orgs/{org_id}/repos/{repo_id}/config:plan`. Apply the plan with `PATCH` or `PUT` to
    `/v2/orgs/{org_id}/repos/{repo_id}/config` using the plan revision and an idempotency key. A
    customer administrator must approve the resulting billing approval proposal in the browser before
    the change takes effect.

    Args:
        org_id (UUID):
        body (AuditCadenceCreate): A new scheduled review: the repository it reviews, the branch
            whose
             pushes refresh its whole-repository review, the ended code-only
             whole-repository review the first refresh relates to, and the credits each
             refresh and each month's refreshes may be given.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditCadenceMutationView | Problem]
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
    body: AuditCadenceCreate,
) -> AuditCadenceMutationView | Problem | None:
    """Adding a legacy code review schedule is unavailable

     This operation returns `409 Conflict` after the browser session, authorization, and Scheduled scans
    private beta checks pass. Without admission to the Scheduled scans private beta, otherwise
    authorized callers receive HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Scheduled scans. Listing retained
    cadences and deleting a retained legacy schedule (`DELETE /v2/orgs/{org_id}/audit-
    cadences/{cadence_id}`) remain available without Scheduled scans admission.

    To change a repository's schedules, plan a change to `scheduled_reviews` with `POST
    /v2/orgs/{org_id}/repos/{repo_id}/config:plan`. Apply the plan with `PATCH` or `PUT` to
    `/v2/orgs/{org_id}/repos/{repo_id}/config` using the plan revision and an idempotency key. A
    customer administrator must approve the resulting billing approval proposal in the browser before
    the change takes effect.

    Args:
        org_id (UUID):
        body (AuditCadenceCreate): A new scheduled review: the repository it reviews, the branch
            whose
             pushes refresh its whole-repository review, the ended code-only
             whole-repository review the first refresh relates to, and the credits each
             refresh and each month's refreshes may be given.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditCadenceMutationView | Problem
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
    body: AuditCadenceCreate,
) -> Response[AuditCadenceMutationView | Problem]:
    """Adding a legacy code review schedule is unavailable

     This operation returns `409 Conflict` after the browser session, authorization, and Scheduled scans
    private beta checks pass. Without admission to the Scheduled scans private beta, otherwise
    authorized callers receive HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Scheduled scans. Listing retained
    cadences and deleting a retained legacy schedule (`DELETE /v2/orgs/{org_id}/audit-
    cadences/{cadence_id}`) remain available without Scheduled scans admission.

    To change a repository's schedules, plan a change to `scheduled_reviews` with `POST
    /v2/orgs/{org_id}/repos/{repo_id}/config:plan`. Apply the plan with `PATCH` or `PUT` to
    `/v2/orgs/{org_id}/repos/{repo_id}/config` using the plan revision and an idempotency key. A
    customer administrator must approve the resulting billing approval proposal in the browser before
    the change takes effect.

    Args:
        org_id (UUID):
        body (AuditCadenceCreate): A new scheduled review: the repository it reviews, the branch
            whose
             pushes refresh its whole-repository review, the ended code-only
             whole-repository review the first refresh relates to, and the credits each
             refresh and each month's refreshes may be given.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AuditCadenceMutationView | Problem]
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
    body: AuditCadenceCreate,
) -> AuditCadenceMutationView | Problem | None:
    """Adding a legacy code review schedule is unavailable

     This operation returns `409 Conflict` after the browser session, authorization, and Scheduled scans
    private beta checks pass. Without admission to the Scheduled scans private beta, otherwise
    authorized callers receive HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Scheduled scans. Listing retained
    cadences and deleting a retained legacy schedule (`DELETE /v2/orgs/{org_id}/audit-
    cadences/{cadence_id}`) remain available without Scheduled scans admission.

    To change a repository's schedules, plan a change to `scheduled_reviews` with `POST
    /v2/orgs/{org_id}/repos/{repo_id}/config:plan`. Apply the plan with `PATCH` or `PUT` to
    `/v2/orgs/{org_id}/repos/{repo_id}/config` using the plan revision and an idempotency key. A
    customer administrator must approve the resulting billing approval proposal in the browser before
    the change takes effect.

    Args:
        org_id (UUID):
        body (AuditCadenceCreate): A new scheduled review: the repository it reviews, the branch
            whose
             pushes refresh its whole-repository review, the ended code-only
             whole-repository review the first refresh relates to, and the credits each
             refresh and each month's refreshes may be given.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AuditCadenceMutationView | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
