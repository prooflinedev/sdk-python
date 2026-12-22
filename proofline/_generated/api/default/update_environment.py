from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.environment_detail import EnvironmentDetail
from ...models.problem import Problem
from ...models.update_environment_request import UpdateEnvironmentRequest
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    *,
    body: UpdateEnvironmentRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/environments/{env_id}".format(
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
) -> EnvironmentDetail | Problem:
    if response.status_code == 200:
        response_200 = EnvironmentDetail.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[EnvironmentDetail | Problem]:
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
    body: UpdateEnvironmentRequest,
) -> Response[EnvironmentDetail | Problem]:
    """Update an environment and rerun setup

     Requires an administrator with a fresh session. Sending `{}` retries setup with the saved
    configuration.

    Turning on `alarm_intake_enabled` requires admission to the Investigations private beta. Turning on
    `deploy_checks_enabled`, `rollout_checks_enabled`, `expectation_reports_enabled` or
    `verification_check_runs_enabled` requires admission to the Verify private beta. Enabling switches
    in both groups requires both admissions.

    Turning switches off, resending saved values and changing unrelated settings do not require either
    admission. Validation and provider restrictions still apply.

    If a required admission is missing, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Choose
    Request access for each required feature.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (UpdateEnvironmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentDetail | Problem]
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
    body: UpdateEnvironmentRequest,
) -> EnvironmentDetail | Problem | None:
    """Update an environment and rerun setup

     Requires an administrator with a fresh session. Sending `{}` retries setup with the saved
    configuration.

    Turning on `alarm_intake_enabled` requires admission to the Investigations private beta. Turning on
    `deploy_checks_enabled`, `rollout_checks_enabled`, `expectation_reports_enabled` or
    `verification_check_runs_enabled` requires admission to the Verify private beta. Enabling switches
    in both groups requires both admissions.

    Turning switches off, resending saved values and changing unrelated settings do not require either
    admission. Validation and provider restrictions still apply.

    If a required admission is missing, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Choose
    Request access for each required feature.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (UpdateEnvironmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentDetail | Problem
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
    body: UpdateEnvironmentRequest,
) -> Response[EnvironmentDetail | Problem]:
    """Update an environment and rerun setup

     Requires an administrator with a fresh session. Sending `{}` retries setup with the saved
    configuration.

    Turning on `alarm_intake_enabled` requires admission to the Investigations private beta. Turning on
    `deploy_checks_enabled`, `rollout_checks_enabled`, `expectation_reports_enabled` or
    `verification_check_runs_enabled` requires admission to the Verify private beta. Enabling switches
    in both groups requires both admissions.

    Turning switches off, resending saved values and changing unrelated settings do not require either
    admission. Validation and provider restrictions still apply.

    If a required admission is missing, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Choose
    Request access for each required feature.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (UpdateEnvironmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EnvironmentDetail | Problem]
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
    body: UpdateEnvironmentRequest,
) -> EnvironmentDetail | Problem | None:
    """Update an environment and rerun setup

     Requires an administrator with a fresh session. Sending `{}` retries setup with the saved
    configuration.

    Turning on `alarm_intake_enabled` requires admission to the Investigations private beta. Turning on
    `deploy_checks_enabled`, `rollout_checks_enabled`, `expectation_reports_enabled` or
    `verification_check_runs_enabled` requires admission to the Verify private beta. Enabling switches
    in both groups requires both admissions.

    Turning switches off, resending saved values and changing unrelated settings do not require either
    admission. Validation and provider restrictions still apply.

    If a required admission is missing, an otherwise authorized request returns HTTP 403 with
    `private_beta_required`. An organization administrator can open Settings → Workspace → General &
    Notifications → Private beta. If the list is collapsed, select Show features in private beta. Choose
    Request access for each required feature.

    Args:
        org_id (UUID):
        env_id (UUID):
        body (UpdateEnvironmentRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EnvironmentDetail | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            client=client,
            body=body,
        )
    ).parsed
