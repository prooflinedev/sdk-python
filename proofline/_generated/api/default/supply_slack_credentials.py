from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.slack_credentials_accepted import SlackCredentialsAccepted
from ...models.slack_installation_credentials import SlackInstallationCredentials
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    installation_id: UUID,
    *,
    body: SlackInstallationCredentials,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/connections/slack/installations/{installation_id}/credentials".format(
            org_id=quote(str(org_id), safe=""),
            installation_id=quote(str(installation_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SlackCredentialsAccepted:
    if response.status_code == 200:
        response_200 = SlackCredentialsAccepted.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SlackCredentialsAccepted]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    installation_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SlackInstallationCredentials,
) -> Response[Problem | SlackCredentialsAccepted]:
    """Supply credentials for a customer Slack app

     Only the administrator who started this installation can supply its bot token and signing secret.
    Neither value is returned. Requires a fresh administrator browser session.

    The organization must have access to the Slack private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Slack. After access ends, authorized
    administrators can still disconnect Slack or cancel an unfinished installation.

    Args:
        org_id (UUID):
        installation_id (UUID):
        body (SlackInstallationCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SlackCredentialsAccepted]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        installation_id=installation_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    installation_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SlackInstallationCredentials,
) -> Problem | SlackCredentialsAccepted | None:
    """Supply credentials for a customer Slack app

     Only the administrator who started this installation can supply its bot token and signing secret.
    Neither value is returned. Requires a fresh administrator browser session.

    The organization must have access to the Slack private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Slack. After access ends, authorized
    administrators can still disconnect Slack or cancel an unfinished installation.

    Args:
        org_id (UUID):
        installation_id (UUID):
        body (SlackInstallationCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SlackCredentialsAccepted
    """

    return sync_detailed(
        org_id=org_id,
        installation_id=installation_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    installation_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SlackInstallationCredentials,
) -> Response[Problem | SlackCredentialsAccepted]:
    """Supply credentials for a customer Slack app

     Only the administrator who started this installation can supply its bot token and signing secret.
    Neither value is returned. Requires a fresh administrator browser session.

    The organization must have access to the Slack private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Slack. After access ends, authorized
    administrators can still disconnect Slack or cancel an unfinished installation.

    Args:
        org_id (UUID):
        installation_id (UUID):
        body (SlackInstallationCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SlackCredentialsAccepted]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        installation_id=installation_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    installation_id: UUID,
    *,
    client: AuthenticatedClient,
    body: SlackInstallationCredentials,
) -> Problem | SlackCredentialsAccepted | None:
    """Supply credentials for a customer Slack app

     Only the administrator who started this installation can supply its bot token and signing secret.
    Neither value is returned. Requires a fresh administrator browser session.

    The organization must have access to the Slack private beta. Without admission, an otherwise
    authorized request returns HTTP 403 with `private_beta_required`. An organization administrator can
    open Settings → Workspace → General & Notifications → Private beta, select Show features in private
    beta if the list is collapsed, then select Request access for Slack. After access ends, authorized
    administrators can still disconnect Slack or cancel an unfinished installation.

    Args:
        org_id (UUID):
        installation_id (UUID):
        body (SlackInstallationCredentials):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SlackCredentialsAccepted
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            installation_id=installation_id,
            client=client,
            body=body,
        )
    ).parsed
