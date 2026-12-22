from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.create_policy_template_version import CreatePolicyTemplateVersion
from ...models.policy_template_view import PolicyTemplateView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    enterprise: UUID,
    template_id: UUID,
    *,
    body: CreatePolicyTemplateVersion,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/enterprises/{enterprise}/policy-templates/{template_id}/versions".format(
            enterprise=quote(str(enterprise), safe=""),
            template_id=quote(str(template_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PolicyTemplateView | Problem:
    if response.status_code == 201:
        response_201 = PolicyTemplateView.from_dict(response.json())

        return response_201

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PolicyTemplateView | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    template_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreatePolicyTemplateVersion,
) -> Response[PolicyTemplateView | Problem]:
    """Create an immutable version of an enterprise policy template

     Appends an immutable version of the same policy kind when `expected_version` matches the template's
    current version.

    Requires an enterprise administrator browser session; bearer, agent and setup tokens are refused.
    Proofline checks for an active organization admitted to the Enterprise IAM private beta. It
    qualifies if it has an accepted link to the enterprise or the acting administrator is a member of
    that organization. An invitation alone does not establish a link. If no organization qualifies,
    otherwise eligible callers receive HTTP 403 with `private_beta_required`.

    To request access, an organization administrator opens the relevant organization’s Settings →
    Workspace → General & Notifications → Private beta, selects Show features in private beta if the
    list is collapsed, then chooses Request access for Enterprise IAM.

    Args:
        enterprise (UUID):
        template_id (UUID):
        body (CreatePolicyTemplateVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyTemplateView | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        template_id=template_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    template_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreatePolicyTemplateVersion,
) -> PolicyTemplateView | Problem | None:
    """Create an immutable version of an enterprise policy template

     Appends an immutable version of the same policy kind when `expected_version` matches the template's
    current version.

    Requires an enterprise administrator browser session; bearer, agent and setup tokens are refused.
    Proofline checks for an active organization admitted to the Enterprise IAM private beta. It
    qualifies if it has an accepted link to the enterprise or the acting administrator is a member of
    that organization. An invitation alone does not establish a link. If no organization qualifies,
    otherwise eligible callers receive HTTP 403 with `private_beta_required`.

    To request access, an organization administrator opens the relevant organization’s Settings →
    Workspace → General & Notifications → Private beta, selects Show features in private beta if the
    list is collapsed, then chooses Request access for Enterprise IAM.

    Args:
        enterprise (UUID):
        template_id (UUID):
        body (CreatePolicyTemplateVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyTemplateView | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        template_id=template_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    template_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreatePolicyTemplateVersion,
) -> Response[PolicyTemplateView | Problem]:
    """Create an immutable version of an enterprise policy template

     Appends an immutable version of the same policy kind when `expected_version` matches the template's
    current version.

    Requires an enterprise administrator browser session; bearer, agent and setup tokens are refused.
    Proofline checks for an active organization admitted to the Enterprise IAM private beta. It
    qualifies if it has an accepted link to the enterprise or the acting administrator is a member of
    that organization. An invitation alone does not establish a link. If no organization qualifies,
    otherwise eligible callers receive HTTP 403 with `private_beta_required`.

    To request access, an organization administrator opens the relevant organization’s Settings →
    Workspace → General & Notifications → Private beta, selects Show features in private beta if the
    list is collapsed, then chooses Request access for Enterprise IAM.

    Args:
        enterprise (UUID):
        template_id (UUID):
        body (CreatePolicyTemplateVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyTemplateView | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        template_id=template_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    template_id: UUID,
    *,
    client: AuthenticatedClient,
    body: CreatePolicyTemplateVersion,
) -> PolicyTemplateView | Problem | None:
    """Create an immutable version of an enterprise policy template

     Appends an immutable version of the same policy kind when `expected_version` matches the template's
    current version.

    Requires an enterprise administrator browser session; bearer, agent and setup tokens are refused.
    Proofline checks for an active organization admitted to the Enterprise IAM private beta. It
    qualifies if it has an accepted link to the enterprise or the acting administrator is a member of
    that organization. An invitation alone does not establish a link. If no organization qualifies,
    otherwise eligible callers receive HTTP 403 with `private_beta_required`.

    To request access, an organization administrator opens the relevant organization’s Settings →
    Workspace → General & Notifications → Private beta, selects Show features in private beta if the
    list is collapsed, then chooses Request access for Enterprise IAM.

    Args:
        enterprise (UUID):
        template_id (UUID):
        body (CreatePolicyTemplateVersion):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyTemplateView | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            template_id=template_id,
            client=client,
            body=body,
        )
    ).parsed
