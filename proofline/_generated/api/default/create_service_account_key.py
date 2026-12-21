from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.created_api_token import CreatedApiToken
from ...models.new_service_key import NewServiceKey
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    service_account_id: UUID,
    *,
    body: NewServiceKey,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/service-accounts/{service_account_id}/keys".format(
            org_id=quote(str(org_id), safe=""),
            service_account_id=quote(str(service_account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CreatedApiToken | Problem:
    if response.status_code == 200:
        response_200 = CreatedApiToken.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CreatedApiToken | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient,
    body: NewServiceKey,
) -> Response[CreatedApiToken | Problem]:
    """Issue a service account key and return its secret once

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
        service_account_id (UUID):
        body (NewServiceKey):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedApiToken | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient,
    body: NewServiceKey,
) -> CreatedApiToken | Problem | None:
    """Issue a service account key and return its secret once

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
        service_account_id (UUID):
        body (NewServiceKey):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedApiToken | Problem
    """

    return sync_detailed(
        org_id=org_id,
        service_account_id=service_account_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient,
    body: NewServiceKey,
) -> Response[CreatedApiToken | Problem]:
    """Issue a service account key and return its secret once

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
        service_account_id (UUID):
        body (NewServiceKey):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreatedApiToken | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        service_account_id=service_account_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    service_account_id: UUID,
    *,
    client: AuthenticatedClient,
    body: NewServiceKey,
) -> CreatedApiToken | Problem | None:
    """Issue a service account key and return its secret once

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
        service_account_id (UUID):
        body (NewServiceKey):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreatedApiToken | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            service_account_id=service_account_id,
            client=client,
            body=body,
        )
    ).parsed
