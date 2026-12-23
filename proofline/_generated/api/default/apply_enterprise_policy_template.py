from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.apply_policy_template import ApplyPolicyTemplate
from ...models.policy_applications_view import PolicyApplicationsView
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    enterprise: UUID,
    template_id: UUID,
    version: int,
    *,
    body: ApplyPolicyTemplate,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/enterprises/{enterprise}/policy-templates/{template_id}/versions/{version}/applications".format(
            enterprise=quote(str(enterprise), safe=""),
            template_id=quote(str(template_id), safe=""),
            version=quote(str(version), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PolicyApplicationsView | Problem:
    if response.status_code == 200:
        response_200 = PolicyApplicationsView.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PolicyApplicationsView | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    enterprise: UUID,
    template_id: UUID,
    version: int,
    *,
    client: AuthenticatedClient,
    body: ApplyPolicyTemplate,
) -> Response[PolicyApplicationsView | Problem]:
    """Apply an enterprise policy template version to linked organizations

     Applies one exact immutable template version to the named linked organizations. Proofline checks
    admission before applying the version to any organization. After admission, each organization's
    transaction rechecks the administrator grant, accepted link and policy-kind delegation under its
    settings lock. HTTP 200 reports per-organization outcomes: `CHANGED`, `UNCHANGED`, `NOT_DELEGATED`
    or `FAILED`. A delegation refusal appears in that organization's audit trail.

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
        version (int):
        body (ApplyPolicyTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyApplicationsView | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        template_id=template_id,
        version=version,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    enterprise: UUID,
    template_id: UUID,
    version: int,
    *,
    client: AuthenticatedClient,
    body: ApplyPolicyTemplate,
) -> PolicyApplicationsView | Problem | None:
    """Apply an enterprise policy template version to linked organizations

     Applies one exact immutable template version to the named linked organizations. Proofline checks
    admission before applying the version to any organization. After admission, each organization's
    transaction rechecks the administrator grant, accepted link and policy-kind delegation under its
    settings lock. HTTP 200 reports per-organization outcomes: `CHANGED`, `UNCHANGED`, `NOT_DELEGATED`
    or `FAILED`. A delegation refusal appears in that organization's audit trail.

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
        version (int):
        body (ApplyPolicyTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyApplicationsView | Problem
    """

    return sync_detailed(
        enterprise=enterprise,
        template_id=template_id,
        version=version,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    enterprise: UUID,
    template_id: UUID,
    version: int,
    *,
    client: AuthenticatedClient,
    body: ApplyPolicyTemplate,
) -> Response[PolicyApplicationsView | Problem]:
    """Apply an enterprise policy template version to linked organizations

     Applies one exact immutable template version to the named linked organizations. Proofline checks
    admission before applying the version to any organization. After admission, each organization's
    transaction rechecks the administrator grant, accepted link and policy-kind delegation under its
    settings lock. HTTP 200 reports per-organization outcomes: `CHANGED`, `UNCHANGED`, `NOT_DELEGATED`
    or `FAILED`. A delegation refusal appears in that organization's audit trail.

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
        version (int):
        body (ApplyPolicyTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PolicyApplicationsView | Problem]
    """

    kwargs = _get_kwargs(
        enterprise=enterprise,
        template_id=template_id,
        version=version,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    enterprise: UUID,
    template_id: UUID,
    version: int,
    *,
    client: AuthenticatedClient,
    body: ApplyPolicyTemplate,
) -> PolicyApplicationsView | Problem | None:
    """Apply an enterprise policy template version to linked organizations

     Applies one exact immutable template version to the named linked organizations. Proofline checks
    admission before applying the version to any organization. After admission, each organization's
    transaction rechecks the administrator grant, accepted link and policy-kind delegation under its
    settings lock. HTTP 200 reports per-organization outcomes: `CHANGED`, `UNCHANGED`, `NOT_DELEGATED`
    or `FAILED`. A delegation refusal appears in that organization's audit trail.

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
        version (int):
        body (ApplyPolicyTemplate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PolicyApplicationsView | Problem
    """

    return (
        await asyncio_detailed(
            enterprise=enterprise,
            template_id=template_id,
            version=version,
            client=client,
            body=body,
        )
    ).parsed
