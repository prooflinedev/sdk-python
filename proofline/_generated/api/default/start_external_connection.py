from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.start_request import StartRequest
from ...models.started import Started
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: StartRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/integrations/external-connections".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | Started:
    if response.status_code == 200:
        response_200 = Started.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | Started]:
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
    body: StartRequest,
) -> Response[Problem | Started]:
    """Start an external connection

     Start consent for Jira Cloud, Confluence Cloud, Linear, Asana, Notion or Google Drive. Requires
    admission to the External context private beta. Without admission, an otherwise authorized request
    returns HTTP 403 with `private_beta_required`. Authorized callers can still list and disconnect
    external connections after admission ends. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for External context. Requires a fresh administrator
    browser session (integration_trust).

    Args:
        org_id (UUID):
        body (StartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Started]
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
    body: StartRequest,
) -> Problem | Started | None:
    """Start an external connection

     Start consent for Jira Cloud, Confluence Cloud, Linear, Asana, Notion or Google Drive. Requires
    admission to the External context private beta. Without admission, an otherwise authorized request
    returns HTTP 403 with `private_beta_required`. Authorized callers can still list and disconnect
    external connections after admission ends. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for External context. Requires a fresh administrator
    browser session (integration_trust).

    Args:
        org_id (UUID):
        body (StartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Started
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
    body: StartRequest,
) -> Response[Problem | Started]:
    """Start an external connection

     Start consent for Jira Cloud, Confluence Cloud, Linear, Asana, Notion or Google Drive. Requires
    admission to the External context private beta. Without admission, an otherwise authorized request
    returns HTTP 403 with `private_beta_required`. Authorized callers can still list and disconnect
    external connections after admission ends. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for External context. Requires a fresh administrator
    browser session (integration_trust).

    Args:
        org_id (UUID):
        body (StartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | Started]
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
    body: StartRequest,
) -> Problem | Started | None:
    """Start an external connection

     Start consent for Jira Cloud, Confluence Cloud, Linear, Asana, Notion or Google Drive. Requires
    admission to the External context private beta. Without admission, an otherwise authorized request
    returns HTTP 403 with `private_beta_required`. Authorized callers can still list and disconnect
    external connections after admission ends. An organization administrator can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for External context. Requires a fresh administrator
    browser session (integration_trust).

    Args:
        org_id (UUID):
        body (StartRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | Started
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
