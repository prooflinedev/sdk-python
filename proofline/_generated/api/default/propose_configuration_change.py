from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_change_proposal import ConfigurationChangeProposal
from ...models.problem import Problem
from ...models.propose_change import ProposeChange
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: ProposeChange,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/config/proposals".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigurationChangeProposal | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationChangeProposal.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ConfigurationChangeProposal | Problem]:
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
    body: ProposeChange,
) -> Response[ConfigurationChangeProposal | Problem]:
    """Propose a configuration change

     Records a proposal for one catalog operation and returns the checked diff. It applies nothing: an
    ordinary proposal returns the `change_id` that applies it, and a sensitive one returns the link
    where an administrator approves it in a fresh browser session. Send a new `request_id` UUID with
    each proposal; repeating a request with the same `request_id` returns the same proposal. An
    `expected_revision` that the value has moved past refuses the proposal. It needs an approved CLI or
    MCP sign-in with `org:configure` and no repository restriction. Operations gated behind a private
    beta (such as Agentic QA, Custom providers, Enterprise IAM, External context, Fixes, Investigations,
    PR automation on GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab,
    Scheduled scans, Slack or Verify) return HTTP 403 with the problem code `private_beta_required` when
    the organization lacks the matching admission; ordinary configuration operations require no private
    beta admission. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ProposeChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationChangeProposal | Problem]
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
    body: ProposeChange,
) -> ConfigurationChangeProposal | Problem | None:
    """Propose a configuration change

     Records a proposal for one catalog operation and returns the checked diff. It applies nothing: an
    ordinary proposal returns the `change_id` that applies it, and a sensitive one returns the link
    where an administrator approves it in a fresh browser session. Send a new `request_id` UUID with
    each proposal; repeating a request with the same `request_id` returns the same proposal. An
    `expected_revision` that the value has moved past refuses the proposal. It needs an approved CLI or
    MCP sign-in with `org:configure` and no repository restriction. Operations gated behind a private
    beta (such as Agentic QA, Custom providers, Enterprise IAM, External context, Fixes, Investigations,
    PR automation on GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab,
    Scheduled scans, Slack or Verify) return HTTP 403 with the problem code `private_beta_required` when
    the organization lacks the matching admission; ordinary configuration operations require no private
    beta admission. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ProposeChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationChangeProposal | Problem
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
    body: ProposeChange,
) -> Response[ConfigurationChangeProposal | Problem]:
    """Propose a configuration change

     Records a proposal for one catalog operation and returns the checked diff. It applies nothing: an
    ordinary proposal returns the `change_id` that applies it, and a sensitive one returns the link
    where an administrator approves it in a fresh browser session. Send a new `request_id` UUID with
    each proposal; repeating a request with the same `request_id` returns the same proposal. An
    `expected_revision` that the value has moved past refuses the proposal. It needs an approved CLI or
    MCP sign-in with `org:configure` and no repository restriction. Operations gated behind a private
    beta (such as Agentic QA, Custom providers, Enterprise IAM, External context, Fixes, Investigations,
    PR automation on GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab,
    Scheduled scans, Slack or Verify) return HTTP 403 with the problem code `private_beta_required` when
    the organization lacks the matching admission; ordinary configuration operations require no private
    beta admission. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ProposeChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationChangeProposal | Problem]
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
    body: ProposeChange,
) -> ConfigurationChangeProposal | Problem | None:
    """Propose a configuration change

     Records a proposal for one catalog operation and returns the checked diff. It applies nothing: an
    ordinary proposal returns the `change_id` that applies it, and a sensitive one returns the link
    where an administrator approves it in a fresh browser session. Send a new `request_id` UUID with
    each proposal; repeating a request with the same `request_id` returns the same proposal. An
    `expected_revision` that the value has moved past refuses the proposal. It needs an approved CLI or
    MCP sign-in with `org:configure` and no repository restriction. Operations gated behind a private
    beta (such as Agentic QA, Custom providers, Enterprise IAM, External context, Fixes, Investigations,
    PR automation on GitHub.com and GitHub Enterprise Server or Merge request automation on GitLab,
    Scheduled scans, Slack or Verify) return HTTP 403 with the problem code `private_beta_required` when
    the organization lacks the matching admission; ordinary configuration operations require no private
    beta admission. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta, select Show features in private beta if the list is collapsed, then
    select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ProposeChange):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationChangeProposal | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
