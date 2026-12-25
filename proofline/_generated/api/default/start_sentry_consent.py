from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.sentry_consent_started import SentryConsentStarted
from ...models.start_sentry_consent import StartSentryConsent
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: StartSentryConsent,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/telemetry-connections/sentry/consent".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | SentryConsentStarted:
    if response.status_code == 200:
        response_200 = SentryConsentStarted.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | SentryConsentStarted]:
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
    body: StartSentryConsent,
) -> Response[Problem | SentryConsentStarted]:
    """Start connecting Sentry by signing in with Sentry

     Only an organization administrator with a fresh browser session can make this change. The
    organization must have access to the Investigations private beta. Open the returned URL in the same
    browser within ten minutes. Signing in with Sentry grants read access only. Sentry alert webhooks
    still need an internal integration's token and client secret. If this deployment registers no Sentry
    OAuth app, the API returns HTTP 503 and starts nothing.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        body (StartSentryConsent): The Sentry organization an administrator asks to connect by
            signing in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SentryConsentStarted]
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
    body: StartSentryConsent,
) -> Problem | SentryConsentStarted | None:
    """Start connecting Sentry by signing in with Sentry

     Only an organization administrator with a fresh browser session can make this change. The
    organization must have access to the Investigations private beta. Open the returned URL in the same
    browser within ten minutes. Signing in with Sentry grants read access only. Sentry alert webhooks
    still need an internal integration's token and client secret. If this deployment registers no Sentry
    OAuth app, the API returns HTTP 503 and starts nothing.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        body (StartSentryConsent): The Sentry organization an administrator asks to connect by
            signing in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SentryConsentStarted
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
    body: StartSentryConsent,
) -> Response[Problem | SentryConsentStarted]:
    """Start connecting Sentry by signing in with Sentry

     Only an organization administrator with a fresh browser session can make this change. The
    organization must have access to the Investigations private beta. Open the returned URL in the same
    browser within ten minutes. Signing in with Sentry grants read access only. Sentry alert webhooks
    still need an internal integration's token and client secret. If this deployment registers no Sentry
    OAuth app, the API returns HTTP 503 and starts nothing.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        body (StartSentryConsent): The Sentry organization an administrator asks to connect by
            signing in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | SentryConsentStarted]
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
    body: StartSentryConsent,
) -> Problem | SentryConsentStarted | None:
    """Start connecting Sentry by signing in with Sentry

     Only an organization administrator with a fresh browser session can make this change. The
    organization must have access to the Investigations private beta. Open the returned URL in the same
    browser within ten minutes. Signing in with Sentry grants read access only. Sentry alert webhooks
    still need an internal integration's token and client secret. If this deployment registers no Sentry
    OAuth app, the API returns HTTP 503 and starts nothing.

    If access is required and the organization lacks it, an otherwise authorized request returns HTTP
    403 with `private_beta_required`. An administrator of that organization can open Settings →
    Workspace → General & Notifications → Private beta, select Show features in private beta if the list
    is collapsed, then select Request access for Investigations.

    Without admission, administrators can still disconnect a provider, unlink an environment or rotate
    credentials on an active connection that signs webhooks.

    Args:
        org_id (UUID):
        body (StartSentryConsent): The Sentry organization an administrator asks to connect by
            signing in.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | SentryConsentStarted
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
