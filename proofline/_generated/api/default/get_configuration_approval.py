from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_approval import ConfigurationApproval
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    approval_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v2/orgs/{org_id}/approvals/{approval_id}".format(
            org_id=quote(str(org_id), safe=""),
            approval_id=quote(str(approval_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigurationApproval | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationApproval.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConfigurationApproval | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ConfigurationApproval | Problem]:
    """Get a configuration approval

     Returns whether a proposed configuration change is `pending` or `expired`, with its target, base
    revision, approval categories and the setting changes, with protected values masked. It never
    returns the submitted input or the submitting credential. An ID that is unknown, belongs to another
    organization or is bound to a repository outside the token's restriction is `not_found`. Reads only:
    it does not approve, apply or extend the proposal.

    Args:
        org_id (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationApproval | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        approval_id=approval_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ConfigurationApproval | Problem | None:
    """Get a configuration approval

     Returns whether a proposed configuration change is `pending` or `expired`, with its target, base
    revision, approval categories and the setting changes, with protected values masked. It never
    returns the submitted input or the submitting credential. An ID that is unknown, belongs to another
    organization or is bound to a repository outside the token's restriction is `not_found`. Reads only:
    it does not approve, apply or extend the proposal.

    Args:
        org_id (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationApproval | Problem
    """

    return sync_detailed(
        org_id=org_id,
        approval_id=approval_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[ConfigurationApproval | Problem]:
    """Get a configuration approval

     Returns whether a proposed configuration change is `pending` or `expired`, with its target, base
    revision, approval categories and the setting changes, with protected values masked. It never
    returns the submitted input or the submitting credential. An ID that is unknown, belongs to another
    organization or is bound to a repository outside the token's restriction is `not_found`. Reads only:
    it does not approve, apply or extend the proposal.

    Args:
        org_id (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationApproval | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        approval_id=approval_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    approval_id: UUID,
    *,
    client: AuthenticatedClient,
) -> ConfigurationApproval | Problem | None:
    """Get a configuration approval

     Returns whether a proposed configuration change is `pending` or `expired`, with its target, base
    revision, approval categories and the setting changes, with protected values masked. It never
    returns the submitted input or the submitting credential. An ID that is unknown, belongs to another
    organization or is bound to a repository outside the token's restriction is `not_found`. Reads only:
    it does not approve, apply or extend the proposal.

    Args:
        org_id (UUID):
        approval_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationApproval | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            approval_id=approval_id,
            client=client,
        )
    ).parsed
