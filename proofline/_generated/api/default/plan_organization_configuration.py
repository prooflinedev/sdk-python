from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.configuration_plan import ConfigurationPlan
from ...models.configuration_plan_request import ConfigurationPlanRequest
from ...models.invalid_configuration_problem_type_0 import InvalidConfigurationProblemType0
from ...models.invalid_plan_request_problem import InvalidPlanRequestProblem
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: ConfigurationPlanRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/config:plan".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem:
    if response.status_code == 200:
        response_200 = ConfigurationPlan.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = InvalidPlanRequestProblem.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 422:

        def _parse_response_422(data: object) -> InvalidConfigurationProblemType0:
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_invalid_configuration_problem_type_0 = (
                InvalidConfigurationProblemType0.from_dict(data)
            )

            return componentsschemas_invalid_configuration_problem_type_0

        response_422 = _parse_response_422(response.json())

        return response_422

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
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
    body: ConfigurationPlanRequest,
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
    """Preview a change to organization configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `api_key_policy` requires
    admission to the Enterprise IAM private beta (leaving it unchanged needs no admission), setting
    `delivery_stall_threshold_minutes` requires admission to the Verify private beta (clearing or
    omitting it needs no admission), turning on `fix_generation_enabled` requires admission to the Fixes
    private beta (retaining an already-on value or turning it off needs no admission), changing model
    bindings to select a `CUSTOM` proof binding without a saved connection requires admission to the
    Custom providers private beta (keeping an unchanged binding, using a saved connection or leaving
    `CUSTOM` needs no admission), and newly setting `pull_request_description` to `PLACEHOLDER` requires
    admission to the private beta Workspace lists as Merge request automation for GitLab organizations
    and PR automation for GitHub.com and GitHub Enterprise Server organizations (retaining a saved
    `PLACEHOLDER`, setting `OFF` or clearing it needs no admission): an otherwise authorized
    organization that lacks the needed admission gets 403 with the problem code `private_beta_required`,
    distinct from `scope_required` or approval requirements. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem]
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
    body: ConfigurationPlanRequest,
) -> (
    ConfigurationPlan
    | InvalidConfigurationProblemType0
    | InvalidPlanRequestProblem
    | Problem
    | None
):
    """Preview a change to organization configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `api_key_policy` requires
    admission to the Enterprise IAM private beta (leaving it unchanged needs no admission), setting
    `delivery_stall_threshold_minutes` requires admission to the Verify private beta (clearing or
    omitting it needs no admission), turning on `fix_generation_enabled` requires admission to the Fixes
    private beta (retaining an already-on value or turning it off needs no admission), changing model
    bindings to select a `CUSTOM` proof binding without a saved connection requires admission to the
    Custom providers private beta (keeping an unchanged binding, using a saved connection or leaving
    `CUSTOM` needs no admission), and newly setting `pull_request_description` to `PLACEHOLDER` requires
    admission to the private beta Workspace lists as Merge request automation for GitLab organizations
    and PR automation for GitHub.com and GitHub Enterprise Server organizations (retaining a saved
    `PLACEHOLDER`, setting `OFF` or clearing it needs no admission): an otherwise authorized
    organization that lacks the needed admission gets 403 with the problem code `private_beta_required`,
    distinct from `scope_required` or approval requirements. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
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
    body: ConfigurationPlanRequest,
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
    """Preview a change to organization configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `api_key_policy` requires
    admission to the Enterprise IAM private beta (leaving it unchanged needs no admission), setting
    `delivery_stall_threshold_minutes` requires admission to the Verify private beta (clearing or
    omitting it needs no admission), turning on `fix_generation_enabled` requires admission to the Fixes
    private beta (retaining an already-on value or turning it off needs no admission), changing model
    bindings to select a `CUSTOM` proof binding without a saved connection requires admission to the
    Custom providers private beta (keeping an unchanged binding, using a saved connection or leaving
    `CUSTOM` needs no admission), and newly setting `pull_request_description` to `PLACEHOLDER` requires
    admission to the private beta Workspace lists as Merge request automation for GitLab organizations
    and PR automation for GitHub.com and GitHub Enterprise Server organizations (retaining a saved
    `PLACEHOLDER`, setting `OFF` or clearing it needs no admission): an otherwise authorized
    organization that lacks the needed admission gets 403 with the problem code `private_beta_required`,
    distinct from `scope_required` or approval requirements. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem]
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
    body: ConfigurationPlanRequest,
) -> (
    ConfigurationPlan
    | InvalidConfigurationProblemType0
    | InvalidPlanRequestProblem
    | Problem
    | None
):
    """Preview a change to organization configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `api_key_policy` requires
    admission to the Enterprise IAM private beta (leaving it unchanged needs no admission), setting
    `delivery_stall_threshold_minutes` requires admission to the Verify private beta (clearing or
    omitting it needs no admission), turning on `fix_generation_enabled` requires admission to the Fixes
    private beta (retaining an already-on value or turning it off needs no admission), changing model
    bindings to select a `CUSTOM` proof binding without a saved connection requires admission to the
    Custom providers private beta (keeping an unchanged binding, using a saved connection or leaving
    `CUSTOM` needs no admission), and newly setting `pull_request_description` to `PLACEHOLDER` requires
    admission to the private beta Workspace lists as Merge request automation for GitLab organizations
    and PR automation for GitHub.com and GitHub Enterprise Server organizations (retaining a saved
    `PLACEHOLDER`, setting `OFF` or clearing it needs no admission): an otherwise authorized
    organization that lacks the needed admission gets 403 with the problem code `private_beta_required`,
    distinct from `scope_required` or approval requirements. An organization administrator can open
    Settings → Workspace → General & Notifications → Private beta, select Show features in private beta
    if the list is collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
        )
    ).parsed
