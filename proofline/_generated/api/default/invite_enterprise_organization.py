from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.invitation_view import InvitationView
from ...models.invite_organization import InviteOrganization
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    enterprise: UUID,
    *,
    body: InviteOrganization,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/enterprises/{enterprise}/organizations".format(
            enterprise=quote(str(enterprise), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> InvitationView | Problem:
    if response.status_code == 201:
        response_201 = InvitationView.from_dict(response.json())

        return response_201

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[InvitationView | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    body: InviteOrganization,
) -> Response[InvitationView | Problem]:
    """Invite an organization to an enterprise

     An enterprise administrator can invite an organization by ID from a browser session. The enterprise
    must have a link to an active organization with beta access, or the administrator must belong to
    one. The invitation grants no access before the organization's owner accepts.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, enterprise administrators can still withdraw invitations and unlink
    organizations.

    Args:
        enterprise (UUID):
        body (InviteOrganization):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvitationView | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    body: InviteOrganization,
) -> InvitationView | Problem | None:
    """Invite an organization to an enterprise

     An enterprise administrator can invite an organization by ID from a browser session. The enterprise
    must have a link to an active organization with beta access, or the administrator must belong to
    one. The invitation grants no access before the organization's owner accepts.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, enterprise administrators can still withdraw invitations and unlink
    organizations.

    Args:
        enterprise (UUID):
        body (InviteOrganization):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvitationView | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    body: InviteOrganization,
) -> Response[InvitationView | Problem]:
    """Invite an organization to an enterprise

     An enterprise administrator can invite an organization by ID from a browser session. The enterprise
    must have a link to an active organization with beta access, or the administrator must belong to
    one. The invitation grants no access before the organization's owner accepts.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, enterprise administrators can still withdraw invitations and unlink
    organizations.

    Args:
        enterprise (UUID):
        body (InviteOrganization):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[InvitationView | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    *,
    client: AuthenticatedClient,
    body: InviteOrganization,
) -> InvitationView | Problem | None:
    """Invite an organization to an enterprise

     An enterprise administrator can invite an organization by ID from a browser session. The enterprise
    must have a link to an active organization with beta access, or the administrator must belong to
    one. The invitation grants no access before the organization's owner accepts.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, enterprise administrators can still withdraw invitations and unlink
    organizations.

    Args:
        enterprise (UUID):
        body (InviteOrganization):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        InvitationView | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            client=client,
            body=body,
        )
    ).parsed
