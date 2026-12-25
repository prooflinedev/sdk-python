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
    repo_id: UUID,
    *,
    body: ConfigurationPlanRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/config:plan".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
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
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfigurationPlanRequest,
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
    """Preview a change to repository configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `scheduled_reviews` requires
    a browser session as one of the customer's own organization administrators (leaving it unchanged
    needs no admission). An otherwise authorized caller gets 403 with the problem code
    `private_beta_required` (distinct from `scope_required` or approval requirements) if the
    organization lacks admission to the Scheduled scans private beta when adding, enabling or editing
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), to the
    Fixes private beta when turning on `fix_prompt_in_comments` (retaining an already-on value or
    turning it off needs no admission), to the private beta Workspace lists as Merge request automation
    for GitLab organizations and PR automation for GitHub.com and GitHub Enterprise Server organizations
    when newly setting `pull_request_description` to `PLACEHOLDER` (retaining a saved `PLACEHOLDER`,
    setting `OFF` or clearing the override needs no admission), or to the External context private beta
    when adding new pins in `document_pins` (retaining existing pins by ID or removing saved pins needs
    no admission). Enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or
    `issue_enrichment` without Merge request automation or PR automation admission is reported in
    `validation` on HTTP 200 (turning them off or leaving them unchanged needs no admission). An
    organization administrator can open Settings → Workspace → General & Notifications → Private beta,
    select Show features in private beta if the list is collapsed, then select Request access for the
    matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    repo_id: UUID,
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
    """Preview a change to repository configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `scheduled_reviews` requires
    a browser session as one of the customer's own organization administrators (leaving it unchanged
    needs no admission). An otherwise authorized caller gets 403 with the problem code
    `private_beta_required` (distinct from `scope_required` or approval requirements) if the
    organization lacks admission to the Scheduled scans private beta when adding, enabling or editing
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), to the
    Fixes private beta when turning on `fix_prompt_in_comments` (retaining an already-on value or
    turning it off needs no admission), to the private beta Workspace lists as Merge request automation
    for GitLab organizations and PR automation for GitHub.com and GitHub Enterprise Server organizations
    when newly setting `pull_request_description` to `PLACEHOLDER` (retaining a saved `PLACEHOLDER`,
    setting `OFF` or clearing the override needs no admission), or to the External context private beta
    when adding new pins in `document_pins` (retaining existing pins by ID or removing saved pins needs
    no admission). Enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or
    `issue_enrichment` without Merge request automation or PR automation admission is reported in
    `validation` on HTTP 200 (turning them off or leaving them unchanged needs no admission). An
    organization administrator can open Settings → Workspace → General & Notifications → Private beta,
    select Show features in private beta if the list is collapsed, then select Request access for the
    matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfigurationPlanRequest,
) -> Response[
    ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem
]:
    """Preview a change to repository configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `scheduled_reviews` requires
    a browser session as one of the customer's own organization administrators (leaving it unchanged
    needs no admission). An otherwise authorized caller gets 403 with the problem code
    `private_beta_required` (distinct from `scope_required` or approval requirements) if the
    organization lacks admission to the Scheduled scans private beta when adding, enabling or editing
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), to the
    Fixes private beta when turning on `fix_prompt_in_comments` (retaining an already-on value or
    turning it off needs no admission), to the private beta Workspace lists as Merge request automation
    for GitLab organizations and PR automation for GitHub.com and GitHub Enterprise Server organizations
    when newly setting `pull_request_description` to `PLACEHOLDER` (retaining a saved `PLACEHOLDER`,
    setting `OFF` or clearing the override needs no admission), or to the External context private beta
    when adding new pins in `document_pins` (retaining existing pins by ID or removing saved pins needs
    no admission). Enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or
    `issue_enrichment` without Merge request automation or PR automation admission is reported in
    `validation` on HTTP 200 (turning them off or leaving them unchanged needs no admission). An
    organization administrator can open Settings → Workspace → General & Notifications → Private beta,
    select Show features in private beta if the list is collapsed, then select Request access for the
    matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ConfigurationPlanRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ConfigurationPlan | InvalidConfigurationProblemType0 | InvalidPlanRequestProblem | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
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
    """Preview a change to repository configuration

     Previews a replacement or patch and returns the base revision, changes by key, validation results
    and required approval categories. The preview hides protected values and saves no change or
    proposal. Ordinary settings require no private beta admission. Changing `scheduled_reviews` requires
    a browser session as one of the customer's own organization administrators (leaving it unchanged
    needs no admission). An otherwise authorized caller gets 403 with the problem code
    `private_beta_required` (distinct from `scope_required` or approval requirements) if the
    organization lacks admission to the Scheduled scans private beta when adding, enabling or editing
    entries in `scheduled_reviews` (disabling or removing saved entries needs no admission), to the
    Fixes private beta when turning on `fix_prompt_in_comments` (retaining an already-on value or
    turning it off needs no admission), to the private beta Workspace lists as Merge request automation
    for GitLab organizations and PR automation for GitHub.com and GitHub Enterprise Server organizations
    when newly setting `pull_request_description` to `PLACEHOLDER` (retaining a saved `PLACEHOLDER`,
    setting `OFF` or clearing the override needs no admission), or to the External context private beta
    when adding new pins in `document_pins` (retaining existing pins by ID or removing saved pins needs
    no admission). Enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or
    `issue_enrichment` without Merge request automation or PR automation admission is reported in
    `validation` on HTTP 200 (turning them off or leaving them unchanged needs no admission). An
    organization administrator can open Settings → Workspace → General & Notifications → Private beta,
    select Show features in private beta if the list is collapsed, then select Request access for the
    matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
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
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
