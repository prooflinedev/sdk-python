from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.role_mutation_view import RoleMutationView
from ...models.update_role import UpdateRole
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    role_id: UUID,
    *,
    body: UpdateRole,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/roles/{role_id}".format(
            org_id=quote(str(org_id), safe=""),
            role_id=quote(str(role_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RoleMutationView:
    if response.status_code == 200:
        response_200 = RoleMutationView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RoleMutationView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRole,
) -> Response[Problem | RoleMutationView]:
    """Update a custom organization role

     Replaces the name, capabilities and archive status at the expected role version. Enterprise
    templates lock the roles they manage. Requires a fresh browser session with permission to manage
    roles.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still list roles and revoke grants.

    Args:
        org_id (UUID):
        role_id (UUID):
        body (UpdateRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RoleMutationView]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        role_id=role_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRole,
) -> Problem | RoleMutationView | None:
    """Update a custom organization role

     Replaces the name, capabilities and archive status at the expected role version. Enterprise
    templates lock the roles they manage. Requires a fresh browser session with permission to manage
    roles.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still list roles and revoke grants.

    Args:
        org_id (UUID):
        role_id (UUID):
        body (UpdateRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RoleMutationView
    """

    return sync_detailed(
        org_id=org_id,
        role_id=role_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRole,
) -> Response[Problem | RoleMutationView]:
    """Update a custom organization role

     Replaces the name, capabilities and archive status at the expected role version. Enterprise
    templates lock the roles they manage. Requires a fresh browser session with permission to manage
    roles.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still list roles and revoke grants.

    Args:
        org_id (UUID):
        role_id (UUID):
        body (UpdateRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RoleMutationView]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        role_id=role_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    role_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateRole,
) -> Problem | RoleMutationView | None:
    """Update a custom organization role

     Replaces the name, capabilities and archive status at the expected role version. Enterprise
    templates lock the roles they manage. Requires a fresh browser session with permission to manage
    roles.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still list roles and revoke grants.

    Args:
        org_id (UUID):
        role_id (UUID):
        body (UpdateRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RoleMutationView
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            role_id=role_id,
            client=client,
            body=body,
        )
    ).parsed
