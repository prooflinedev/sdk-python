from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.revoked_automatic_fix_rule import RevokedAutomaticFixRule
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    rule_id: UUID,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/fix-rules/{rule_id}".format(
            org_id=quote(str(org_id), safe=""),
            rule_id=quote(str(rule_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RevokedAutomaticFixRule:
    if response.status_code == 200:
        response_200 = RevokedAutomaticFixRule.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RevokedAutomaticFixRule]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    rule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | RevokedAutomaticFixRule]:
    """Revoke an automatic fix rule

     Revokes one automatic fix rule of the organization and leaves other rules live. Repeating the
    request for a rule already revoked succeeds and changes nothing. Another organization's rule is not
    found. Requires a recent browser session of an organization owner; API tokens and delegated
    administrators are refused.

    Args:
        org_id (UUID):
        rule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RevokedAutomaticFixRule]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        rule_id=rule_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    rule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | RevokedAutomaticFixRule | None:
    """Revoke an automatic fix rule

     Revokes one automatic fix rule of the organization and leaves other rules live. Repeating the
    request for a rule already revoked succeeds and changes nothing. Another organization's rule is not
    found. Requires a recent browser session of an organization owner; API tokens and delegated
    administrators are refused.

    Args:
        org_id (UUID):
        rule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RevokedAutomaticFixRule
    """

    return sync_detailed(
        org_id=org_id,
        rule_id=rule_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    rule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Response[Problem | RevokedAutomaticFixRule]:
    """Revoke an automatic fix rule

     Revokes one automatic fix rule of the organization and leaves other rules live. Repeating the
    request for a rule already revoked succeeds and changes nothing. Another organization's rule is not
    found. Requires a recent browser session of an organization owner; API tokens and delegated
    administrators are refused.

    Args:
        org_id (UUID):
        rule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RevokedAutomaticFixRule]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        rule_id=rule_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    rule_id: UUID,
    *,
    client: AuthenticatedClient,
) -> Problem | RevokedAutomaticFixRule | None:
    """Revoke an automatic fix rule

     Revokes one automatic fix rule of the organization and leaves other rules live. Repeating the
    request for a rule already revoked succeeds and changes nothing. Another organization's rule is not
    found. Requires a recent browser session of an organization owner; API tokens and delegated
    administrators are refused.

    Args:
        org_id (UUID):
        rule_id (UUID):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RevokedAutomaticFixRule
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            rule_id=rule_id,
            client=client,
        )
    ).parsed
