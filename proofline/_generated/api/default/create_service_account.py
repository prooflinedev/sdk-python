from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.new_service_account import NewServiceAccount
from ...models.problem import Problem
from ...models.service_account_view import ServiceAccountView
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: NewServiceAccount,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/service-accounts".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ServiceAccountView:
    if response.status_code == 201:
        response_201 = ServiceAccountView.from_dict(response.json())

        return response_201

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ServiceAccountView]:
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
    body: NewServiceAccount,
) -> Response[Problem | ServiceAccountView]:
    """Create a service account

     Only a customer organization administrator with a fresh browser session can make this change.

    Creating a service account, granting repository access or issuing a key requires admission to the
    Enterprise IAM private beta. Without admission, an otherwise authorized request returns HTTP 403
    with `private_beta_required`. An organization administrator can open Settings → Workspace → General
    & Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Enterprise IAM.

    Without admission, authorized administrators can still list service accounts, disable accounts and
    revoke repository grants. Personal API tokens do not require Enterprise IAM.

    Args:
        org_id (UUID):
        body (NewServiceAccount):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ServiceAccountView]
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
    body: NewServiceAccount,
) -> Problem | ServiceAccountView | None:
    """Create a service account

     Only a customer organization administrator with a fresh browser session can make this change.

    Creating a service account, granting repository access or issuing a key requires admission to the
    Enterprise IAM private beta. Without admission, an otherwise authorized request returns HTTP 403
    with `private_beta_required`. An organization administrator can open Settings → Workspace → General
    & Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Enterprise IAM.

    Without admission, authorized administrators can still list service accounts, disable accounts and
    revoke repository grants. Personal API tokens do not require Enterprise IAM.

    Args:
        org_id (UUID):
        body (NewServiceAccount):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ServiceAccountView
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
    body: NewServiceAccount,
) -> Response[Problem | ServiceAccountView]:
    """Create a service account

     Only a customer organization administrator with a fresh browser session can make this change.

    Creating a service account, granting repository access or issuing a key requires admission to the
    Enterprise IAM private beta. Without admission, an otherwise authorized request returns HTTP 403
    with `private_beta_required`. An organization administrator can open Settings → Workspace → General
    & Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Enterprise IAM.

    Without admission, authorized administrators can still list service accounts, disable accounts and
    revoke repository grants. Personal API tokens do not require Enterprise IAM.

    Args:
        org_id (UUID):
        body (NewServiceAccount):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ServiceAccountView]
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
    body: NewServiceAccount,
) -> Problem | ServiceAccountView | None:
    """Create a service account

     Only a customer organization administrator with a fresh browser session can make this change.

    Creating a service account, granting repository access or issuing a key requires admission to the
    Enterprise IAM private beta. Without admission, an otherwise authorized request returns HTTP 403
    with `private_beta_required`. An organization administrator can open Settings → Workspace → General
    & Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for Enterprise IAM.

    Without admission, authorized administrators can still list service accounts, disable accounts and
    revoke repository grants. Personal API tokens do not require Enterprise IAM.

    Args:
        org_id (UUID):
        body (NewServiceAccount):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ServiceAccountView
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
