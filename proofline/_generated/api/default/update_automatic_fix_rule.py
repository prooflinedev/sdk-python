from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.fix_rule import FixRule
from ...models.fix_rule_update import FixRuleUpdate
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: FixRuleUpdate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/fix-rules".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> FixRule | Problem:
    if response.status_code == 200:
        response_200 = FixRule.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[FixRule | Problem]:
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
    body: FixRuleUpdate,
) -> Response[FixRule | Problem]:
    """Grant or replace an automatic fix rule

     Grants or replaces the live automatic fix rule for one environment and repository pair, leaving
    other pairs untouched. Repeating the same scope returns the live rule. Only an organization owner
    with a recent browser session can grant a rule. Proofline refuses API tokens and delegated
    administrators. Requires admission to the Fixes private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Authorized callers can still list
    rules and owners can revoke them after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Fixes.

    Args:
        org_id (UUID):
        body (FixRuleUpdate): A save of a pair's rule (`PUT /v2/orgs/{org_id}/fix-rules`): the
            scope to
             grant and the pair's grant that the saving administrator reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FixRule | Problem]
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
    body: FixRuleUpdate,
) -> FixRule | Problem | None:
    """Grant or replace an automatic fix rule

     Grants or replaces the live automatic fix rule for one environment and repository pair, leaving
    other pairs untouched. Repeating the same scope returns the live rule. Only an organization owner
    with a recent browser session can grant a rule. Proofline refuses API tokens and delegated
    administrators. Requires admission to the Fixes private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Authorized callers can still list
    rules and owners can revoke them after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Fixes.

    Args:
        org_id (UUID):
        body (FixRuleUpdate): A save of a pair's rule (`PUT /v2/orgs/{org_id}/fix-rules`): the
            scope to
             grant and the pair's grant that the saving administrator reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FixRule | Problem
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
    body: FixRuleUpdate,
) -> Response[FixRule | Problem]:
    """Grant or replace an automatic fix rule

     Grants or replaces the live automatic fix rule for one environment and repository pair, leaving
    other pairs untouched. Repeating the same scope returns the live rule. Only an organization owner
    with a recent browser session can grant a rule. Proofline refuses API tokens and delegated
    administrators. Requires admission to the Fixes private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Authorized callers can still list
    rules and owners can revoke them after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Fixes.

    Args:
        org_id (UUID):
        body (FixRuleUpdate): A save of a pair's rule (`PUT /v2/orgs/{org_id}/fix-rules`): the
            scope to
             grant and the pair's grant that the saving administrator reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[FixRule | Problem]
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
    body: FixRuleUpdate,
) -> FixRule | Problem | None:
    """Grant or replace an automatic fix rule

     Grants or replaces the live automatic fix rule for one environment and repository pair, leaving
    other pairs untouched. Repeating the same scope returns the live rule. Only an organization owner
    with a recent browser session can grant a rule. Proofline refuses API tokens and delegated
    administrators. Requires admission to the Fixes private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. Authorized callers can still list
    rules and owners can revoke them after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Fixes.

    Args:
        org_id (UUID):
        body (FixRuleUpdate): A save of a pair's rule (`PUT /v2/orgs/{org_id}/fix-rules`): the
            scope to
             grant and the pair's grant that the saving administrator reviewed.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        FixRule | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
