from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.issue_sso_domain_challenge import IssueSsoDomainChallenge
from ...models.problem import Problem
from ...models.sso_domain_challenge import SsoDomainChallenge
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: IssueSsoDomainChallenge,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/sso/enterprise-connection/domain-challenges".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SsoDomainChallenge:
    if response.status_code == 200:
        response_200 = SsoDomainChallenge.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SsoDomainChallenge]:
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
    body: IssueSsoDomainChallenge,
) -> Response[Problem | SsoDomainChallenge]:
    """Issue an SSO domain ownership challenge

     Issue or read the DNS TXT domain ownership challenge for an organization's enterprise SSO domain.
    Requires a fresh full browser session for an organization administrator.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still read SSO status and organization administrators can
    disable SSO enforcement.

    Args:
        org_id (UUID):
        body (IssueSsoDomainChallenge): Request body for `POST /v2/orgs/{org_id}/sso/enterprise-
            connection/domain-challenges`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SsoDomainChallenge]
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
    body: IssueSsoDomainChallenge,
) -> Problem | SsoDomainChallenge | None:
    """Issue an SSO domain ownership challenge

     Issue or read the DNS TXT domain ownership challenge for an organization's enterprise SSO domain.
    Requires a fresh full browser session for an organization administrator.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still read SSO status and organization administrators can
    disable SSO enforcement.

    Args:
        org_id (UUID):
        body (IssueSsoDomainChallenge): Request body for `POST /v2/orgs/{org_id}/sso/enterprise-
            connection/domain-challenges`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SsoDomainChallenge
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
    body: IssueSsoDomainChallenge,
) -> Response[Problem | SsoDomainChallenge]:
    """Issue an SSO domain ownership challenge

     Issue or read the DNS TXT domain ownership challenge for an organization's enterprise SSO domain.
    Requires a fresh full browser session for an organization administrator.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still read SSO status and organization administrators can
    disable SSO enforcement.

    Args:
        org_id (UUID):
        body (IssueSsoDomainChallenge): Request body for `POST /v2/orgs/{org_id}/sso/enterprise-
            connection/domain-challenges`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SsoDomainChallenge]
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
    body: IssueSsoDomainChallenge,
) -> Problem | SsoDomainChallenge | None:
    """Issue an SSO domain ownership challenge

     Issue or read the DNS TXT domain ownership challenge for an organization's enterprise SSO domain.
    Requires a fresh full browser session for an organization administrator.

    Without admission to the Enterprise IAM private beta, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for Enterprise IAM.

    After access ends, authorized users can still read SSO status and organization administrators can
    disable SSO enforcement.

    Args:
        org_id (UUID):
        body (IssueSsoDomainChallenge): Request body for `POST /v2/orgs/{org_id}/sso/enterprise-
            connection/domain-challenges`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SsoDomainChallenge
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
