from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.deploy_signals_refused import DeploySignalsRefused
from ...models.deploy_signals_request import DeploySignalsRequest
from ...models.deploy_signals_response import DeploySignalsResponse
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    *,
    body: DeploySignalsRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/deploy-verification/signals".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeploySignalsRefused | DeploySignalsResponse | Problem:
    if response.status_code == 200:
        response_200 = DeploySignalsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = DeploySignalsRefused.from_dict(response.json())

        return response_400

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeploySignalsRefused | DeploySignalsResponse | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeploySignalsRequest,
) -> Response[DeploySignalsRefused | DeploySignalsResponse | Problem]:
    """Replace an environment's deploy verification signals

     Replace up to 10 telemetry signals for this environment. Supply `expected_signal_ids` from the last
    read to reject concurrent changes with HTTP 409. Requires `MANAGE_ENVIRONMENTS`. Clearing saved
    signals with `signals: []` requires no private beta admission. Saving a non-empty list requires
    admission to the Verify private beta. Without admission, an otherwise authorized request returns
    HTTP 403 with `private_beta_required` for a non-empty list. Authorized callers can still read saved
    signals and recorded verifications after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Verify. Returns the active signals, oldest
    first.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose watched signals are replaced.
        body (DeploySignalsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploySignalsRefused | DeploySignalsResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeploySignalsRequest,
) -> DeploySignalsRefused | DeploySignalsResponse | Problem | None:
    """Replace an environment's deploy verification signals

     Replace up to 10 telemetry signals for this environment. Supply `expected_signal_ids` from the last
    read to reject concurrent changes with HTTP 409. Requires `MANAGE_ENVIRONMENTS`. Clearing saved
    signals with `signals: []` requires no private beta admission. Saving a non-empty list requires
    admission to the Verify private beta. Without admission, an otherwise authorized request returns
    HTTP 403 with `private_beta_required` for a non-empty list. Authorized callers can still read saved
    signals and recorded verifications after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Verify. Returns the active signals, oldest
    first.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose watched signals are replaced.
        body (DeploySignalsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploySignalsRefused | DeploySignalsResponse | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeploySignalsRequest,
) -> Response[DeploySignalsRefused | DeploySignalsResponse | Problem]:
    """Replace an environment's deploy verification signals

     Replace up to 10 telemetry signals for this environment. Supply `expected_signal_ids` from the last
    read to reject concurrent changes with HTTP 409. Requires `MANAGE_ENVIRONMENTS`. Clearing saved
    signals with `signals: []` requires no private beta admission. Saving a non-empty list requires
    admission to the Verify private beta. Without admission, an otherwise authorized request returns
    HTTP 403 with `private_beta_required` for a non-empty list. Authorized callers can still read saved
    signals and recorded verifications after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Verify. Returns the active signals, oldest
    first.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose watched signals are replaced.
        body (DeploySignalsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeploySignalsRefused | DeploySignalsResponse | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeploySignalsRequest,
) -> DeploySignalsRefused | DeploySignalsResponse | Problem | None:
    """Replace an environment's deploy verification signals

     Replace up to 10 telemetry signals for this environment. Supply `expected_signal_ids` from the last
    read to reject concurrent changes with HTTP 409. Requires `MANAGE_ENVIRONMENTS`. Clearing saved
    signals with `signals: []` requires no private beta admission. Saving a non-empty list requires
    admission to the Verify private beta. Without admission, an otherwise authorized request returns
    HTTP 403 with `private_beta_required` for a non-empty list. Authorized callers can still read saved
    signals and recorded verifications after admission ends. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for Verify. Returns the active signals, oldest
    first.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose watched signals are replaced.
        body (DeploySignalsRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeploySignalsRefused | DeploySignalsResponse | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
            body=body,
        )
    ).parsed
