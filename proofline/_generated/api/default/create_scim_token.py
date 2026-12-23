from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.created_scim_token import CreatedScimToken
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/scim/tokens".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CreatedScimToken | Problem:
    if response.status_code == 200:
        response_200 = CreatedScimToken.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CreatedScimToken | Problem]:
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
) -> Response[CreatedScimToken | Problem]:
    """Create a SCIM provisioning token

     Issue a SCIM bearer token for directory sync. The organization owner needs a fresh full browser
    session. Requires admission to the Enterprise IAM private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Owners can still list and revoke
    SCIM tokens after admission ends. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedScimToken | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CreatedScimToken | Problem | None:
    """Create a SCIM provisioning token

     Issue a SCIM bearer token for directory sync. The organization owner needs a fresh full browser
    session. Requires admission to the Enterprise IAM private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Owners can still list and revoke
    SCIM tokens after admission ends. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedScimToken | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[CreatedScimToken | Problem]:
    """Create a SCIM provisioning token

     Issue a SCIM bearer token for directory sync. The organization owner needs a fresh full browser
    session. Requires admission to the Enterprise IAM private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Owners can still list and revoke
    SCIM tokens after admission ends. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedScimToken | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
) -> CreatedScimToken | Problem | None:
    """Create a SCIM provisioning token

     Issue a SCIM bearer token for directory sync. The organization owner needs a fresh full browser
    session. Requires admission to the Enterprise IAM private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Owners can still list and revoke
    SCIM tokens after admission ends. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    Args:
        org_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedScimToken | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
        )
    ).parsed
