from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.accept_link import AcceptLink
from ...models.accepted_enterprise_link import AcceptedEnterpriseLink
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: AcceptLink,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/enterprise-link/accept".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AcceptedEnterpriseLink | Problem:
    if response.status_code == 200:
        response_200 = AcceptedEnterpriseLink.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AcceptedEnterpriseLink | Problem]:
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
    body: AcceptLink,
) -> Response[AcceptedEnterpriseLink | Problem]:
    """Accept an enterprise invitation

     The organization's GitHub owner or GitLab root Owner accepts the invitation and selects the policies
    to delegate. Acceptance requires a browser session and beta access for the invited organization.
    Delegating ROLE requires sign-in within the last 24 hours. A changed settings revision returns 409
    when settings_revision is supplied.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, organization owners can still decline invitations and unlink the enterprise.

    Args:
        org_id (UUID):
        body (AcceptLink):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptedEnterpriseLink | Problem]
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
    body: AcceptLink,
) -> AcceptedEnterpriseLink | Problem | None:
    """Accept an enterprise invitation

     The organization's GitHub owner or GitLab root Owner accepts the invitation and selects the policies
    to delegate. Acceptance requires a browser session and beta access for the invited organization.
    Delegating ROLE requires sign-in within the last 24 hours. A changed settings revision returns 409
    when settings_revision is supplied.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, organization owners can still decline invitations and unlink the enterprise.

    Args:
        org_id (UUID):
        body (AcceptLink):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptedEnterpriseLink | Problem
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
    body: AcceptLink,
) -> Response[AcceptedEnterpriseLink | Problem]:
    """Accept an enterprise invitation

     The organization's GitHub owner or GitLab root Owner accepts the invitation and selects the policies
    to delegate. Acceptance requires a browser session and beta access for the invited organization.
    Delegating ROLE requires sign-in within the last 24 hours. A changed settings revision returns 409
    when settings_revision is supplied.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, organization owners can still decline invitations and unlink the enterprise.

    Args:
        org_id (UUID):
        body (AcceptLink):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AcceptedEnterpriseLink | Problem]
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
    body: AcceptLink,
) -> AcceptedEnterpriseLink | Problem | None:
    """Accept an enterprise invitation

     The organization's GitHub owner or GitLab root Owner accepts the invitation and selects the policies
    to delegate. Acceptance requires a browser session and beta access for the invited organization.
    Delegating ROLE requires sign-in within the last 24 hours. A changed settings revision returns 409
    when settings_revision is supplied.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, organization owners can still decline invitations and unlink the enterprise.

    Args:
        org_id (UUID):
        body (AcceptLink):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AcceptedEnterpriseLink | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
