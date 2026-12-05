from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.enterprise_configuration_approval import EnterpriseConfigurationApproval
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    enterprise: UUID,
    approval_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/enterprises/{enterprise}/approvals/{approval_id}".format(
            enterprise=quote(str(enterprise), safe=""),
            approval_id=quote(str(approval_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> EnterpriseConfigurationApproval | Problem:
    if response.status_code == 200:
        response_200 = EnterpriseConfigurationApproval.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnterpriseConfigurationApproval | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseConfigurationApproval | Problem]:
    """Read an enterprise configuration approval

     Returns the status of one proposed enterprise settings change: `pending`, `expired`, `applied` or
    `rejected`, with the setting changes, protected values masked, its approval categories and its
    expiry. A recorded decision takes precedence over expiry and adds `decided_at`. The read changes
    nothing. An enterprise administrator's session or an enterprise read grant for this enterprise can
    call it. An unknown proposal, an organization's proposal and another enterprise's proposal return
    `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseConfigurationApproval | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        approval_id=approval_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnterpriseConfigurationApproval | Problem | None:
    """Read an enterprise configuration approval

     Returns the status of one proposed enterprise settings change: `pending`, `expired`, `applied` or
    `rejected`, with the setting changes, protected values masked, its approval categories and its
    expiry. A recorded decision takes precedence over expiry and adds `decided_at`. The read changes
    nothing. An enterprise administrator's session or an enterprise read grant for this enterprise can
    call it. An unknown proposal, an organization's proposal and another enterprise's proposal return
    `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseConfigurationApproval | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        approval_id=approval_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[EnterpriseConfigurationApproval | Problem]:
    """Read an enterprise configuration approval

     Returns the status of one proposed enterprise settings change: `pending`, `expired`, `applied` or
    `rejected`, with the setting changes, protected values masked, its approval categories and its
    expiry. A recorded decision takes precedence over expiry and adds `decided_at`. The read changes
    nothing. An enterprise administrator's session or an enterprise read grant for this enterprise can
    call it. An unknown proposal, an organization's proposal and another enterprise's proposal return
    `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnterpriseConfigurationApproval | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        approval_id=approval_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> EnterpriseConfigurationApproval | Problem | None:
    """Read an enterprise configuration approval

     Returns the status of one proposed enterprise settings change: `pending`, `expired`, `applied` or
    `rejected`, with the setting changes, protected values masked, its approval categories and its
    expiry. A recorded decision takes precedence over expiry and adds `decided_at`. The read changes
    nothing. An enterprise administrator's session or an enterprise read grant for this enterprise can
    call it. An unknown proposal, an organization's proposal and another enterprise's proposal return
    `urn:proofline:api:v2:not_found`.

    Args:
        enterprise (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnterpriseConfigurationApproval | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            approval_id=approval_id,
            client=client,
        )
    ).parsed
