from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.rule_definition_view import RuleDefinitionView
from ...models.update_review_rule import UpdateReviewRule
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    rule_id: UUID,
    *,
    body: UpdateReviewRule,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/review-rules/{rule_id}".format(
            org_id=quote(str(org_id), safe=""),
            rule_id=quote(str(rule_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | RuleDefinitionView:
    if response.status_code == 200:
        response_200 = RuleDefinitionView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | RuleDefinitionView]:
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
    body: UpdateReviewRule,
) -> Response[Problem | RuleDefinitionView]:
    """Update a review rule

     Appends a new revision to a review rule using optimistic concurrency (`expected_revision`). Takes a
    browser session of an authorized administrator.

    Args:
        org_id (UUID):
        rule_id (UUID):
        body (UpdateReviewRule):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RuleDefinitionView]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        rule_id=rule_id,
        body=body,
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
    body: UpdateReviewRule,
) -> Problem | RuleDefinitionView | None:
    """Update a review rule

     Appends a new revision to a review rule using optimistic concurrency (`expected_revision`). Takes a
    browser session of an authorized administrator.

    Args:
        org_id (UUID):
        rule_id (UUID):
        body (UpdateReviewRule):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RuleDefinitionView
    """

    return sync_detailed(
        org_id=org_id,
        rule_id=rule_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    rule_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateReviewRule,
) -> Response[Problem | RuleDefinitionView]:
    """Update a review rule

     Appends a new revision to a review rule using optimistic concurrency (`expected_revision`). Takes a
    browser session of an authorized administrator.

    Args:
        org_id (UUID):
        rule_id (UUID):
        body (UpdateReviewRule):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | RuleDefinitionView]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        rule_id=rule_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    rule_id: UUID,
    *,
    client: AuthenticatedClient,
    body: UpdateReviewRule,
) -> Problem | RuleDefinitionView | None:
    """Update a review rule

     Appends a new revision to a review rule using optimistic concurrency (`expected_revision`). Takes a
    browser session of an authorized administrator.

    Args:
        org_id (UUID):
        rule_id (UUID):
        body (UpdateReviewRule):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | RuleDefinitionView
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            rule_id=rule_id,
            client=client,
            body=body,
        )
    ).parsed
