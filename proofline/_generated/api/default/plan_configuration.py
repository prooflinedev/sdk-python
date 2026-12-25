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
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    *,
    body: ConfigurationPlanRequest,
    repository_id: None | Unset | UUID = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_repository_id: None | str | Unset
    if isinstance(repository_id, Unset):
        json_repository_id = UNSET
    elif isinstance(repository_id, UUID):
        json_repository_id = str(repository_id)
    else:
        json_repository_id = repository_id
    params["repository_id"] = json_repository_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/config/plan".format(
            org_id=quote(str(org_id), safe=""),
        ),
        "params": params,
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

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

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
    repository_id: None | Unset | UUID = UNSET,
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
    """Preview a change to organization or repository settings

     Previews a replacement or patch of the organization layer, or of one repository's layer with
    repository_id. Returns the base revision, changes by key, validation results and required approval
    categories, and saves nothing. A key the pinned file declares is refused as `key_owned_by_file` with
    its path, commit and line, and a key a higher layer locks as `key_locked`. The result equals the
    organization and repository plan routes'. Ordinary settings require no private beta admission. An
    otherwise authorized request receives HTTP 403 with the problem code `private_beta_required` when a
    change needs admission to a private beta the organization lacks: Enterprise IAM to change
    `api_key_policy`, Verify to set `delivery_stall_threshold_minutes`, Fixes to turn on
    `fix_generation_enabled` or `fix_prompt_in_comments` (retaining an already-on value or turning
    either off needs no admission), Custom providers to select a `CUSTOM` proof binding without a saved
    connection, the automation private beta (listed in Workspace as PR automation for GitHub.com and
    GitHub Enterprise Server organizations and Merge request automation for GitLab organizations) to
    newly set `pull_request_description` to `PLACEHOLDER`, Scheduled scans to add, enable or edit
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), or External
    context to add new pins in `document_pins`. Enabling `path_labels`, `reviewer_routing`,
    `post_merge_actions` or `issue_enrichment` without PR automation or Merge request automation
    admission is reported in `validation` on HTTP 200 (turning them off or leaving them unchanged needs
    no admission). An organization administrator can open Settings → Workspace → General & Notifications
    → Private beta, select Show features in private beta if the list is collapsed, then select Request
    access for the matching feature.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.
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
        repository_id=repository_id,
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
    repository_id: None | Unset | UUID = UNSET,
) -> (
    ConfigurationPlan
    | InvalidConfigurationProblemType0
    | InvalidPlanRequestProblem
    | Problem
    | None
):
    """Preview a change to organization or repository settings

     Previews a replacement or patch of the organization layer, or of one repository's layer with
    repository_id. Returns the base revision, changes by key, validation results and required approval
    categories, and saves nothing. A key the pinned file declares is refused as `key_owned_by_file` with
    its path, commit and line, and a key a higher layer locks as `key_locked`. The result equals the
    organization and repository plan routes'. Ordinary settings require no private beta admission. An
    otherwise authorized request receives HTTP 403 with the problem code `private_beta_required` when a
    change needs admission to a private beta the organization lacks: Enterprise IAM to change
    `api_key_policy`, Verify to set `delivery_stall_threshold_minutes`, Fixes to turn on
    `fix_generation_enabled` or `fix_prompt_in_comments` (retaining an already-on value or turning
    either off needs no admission), Custom providers to select a `CUSTOM` proof binding without a saved
    connection, the automation private beta (listed in Workspace as PR automation for GitHub.com and
    GitHub Enterprise Server organizations and Merge request automation for GitLab organizations) to
    newly set `pull_request_description` to `PLACEHOLDER`, Scheduled scans to add, enable or edit
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), or External
    context to add new pins in `document_pins`. Enabling `path_labels`, `reviewer_routing`,
    `post_merge_actions` or `issue_enrichment` without PR automation or Merge request automation
    admission is reported in `validation` on HTTP 200 (turning them off or leaving them unchanged needs
    no admission). An organization administrator can open Settings → Workspace → General & Notifications
    → Private beta, select Show features in private beta if the list is collapsed, then select Request
    access for the matching feature.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.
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
        repository_id=repository_id,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfigurationPlanRequest,
    repository_id: None | Unset | UUID = UNSET,
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
    """Preview a change to organization or repository settings

     Previews a replacement or patch of the organization layer, or of one repository's layer with
    repository_id. Returns the base revision, changes by key, validation results and required approval
    categories, and saves nothing. A key the pinned file declares is refused as `key_owned_by_file` with
    its path, commit and line, and a key a higher layer locks as `key_locked`. The result equals the
    organization and repository plan routes'. Ordinary settings require no private beta admission. An
    otherwise authorized request receives HTTP 403 with the problem code `private_beta_required` when a
    change needs admission to a private beta the organization lacks: Enterprise IAM to change
    `api_key_policy`, Verify to set `delivery_stall_threshold_minutes`, Fixes to turn on
    `fix_generation_enabled` or `fix_prompt_in_comments` (retaining an already-on value or turning
    either off needs no admission), Custom providers to select a `CUSTOM` proof binding without a saved
    connection, the automation private beta (listed in Workspace as PR automation for GitHub.com and
    GitHub Enterprise Server organizations and Merge request automation for GitLab organizations) to
    newly set `pull_request_description` to `PLACEHOLDER`, Scheduled scans to add, enable or edit
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), or External
    context to add new pins in `document_pins`. Enabling `path_labels`, `reviewer_routing`,
    `post_merge_actions` or `issue_enrichment` without PR automation or Merge request automation
    admission is reported in `validation` on HTTP 200 (turning them off or leaving them unchanged needs
    no admission). An organization administrator can open Settings → Workspace → General & Notifications
    → Private beta, select Show features in private beta if the list is collapsed, then select Request
    access for the matching feature.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.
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
        repository_id=repository_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfigurationPlanRequest,
    repository_id: None | Unset | UUID = UNSET,
) -> (
    ConfigurationPlan
    | InvalidConfigurationProblemType0
    | InvalidPlanRequestProblem
    | Problem
    | None
):
    """Preview a change to organization or repository settings

     Previews a replacement or patch of the organization layer, or of one repository's layer with
    repository_id. Returns the base revision, changes by key, validation results and required approval
    categories, and saves nothing. A key the pinned file declares is refused as `key_owned_by_file` with
    its path, commit and line, and a key a higher layer locks as `key_locked`. The result equals the
    organization and repository plan routes'. Ordinary settings require no private beta admission. An
    otherwise authorized request receives HTTP 403 with the problem code `private_beta_required` when a
    change needs admission to a private beta the organization lacks: Enterprise IAM to change
    `api_key_policy`, Verify to set `delivery_stall_threshold_minutes`, Fixes to turn on
    `fix_generation_enabled` or `fix_prompt_in_comments` (retaining an already-on value or turning
    either off needs no admission), Custom providers to select a `CUSTOM` proof binding without a saved
    connection, the automation private beta (listed in Workspace as PR automation for GitHub.com and
    GitHub Enterprise Server organizations and Merge request automation for GitLab organizations) to
    newly set `pull_request_description` to `PLACEHOLDER`, Scheduled scans to add, enable or edit
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), or External
    context to add new pins in `document_pins`. Enabling `path_labels`, `reviewer_routing`,
    `post_merge_actions` or `issue_enrichment` without PR automation or Merge request automation
    admission is reported in `validation` on HTTP 200 (turning them off or leaving them unchanged needs
    no admission). An organization administrator can open Settings → Workspace → General & Notifications
    → Private beta, select Show features in private beta if the list is collapsed, then select Request
    access for the matching feature.

    Args:
        org_id (UUID):
        repository_id (None | Unset | UUID): Resolve or plan this repository's layer instead of
            the organization's.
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
            repository_id=repository_id,
        )
    ).parsed
