from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.approval_required_problem import ApprovalRequiredProblem
from ...models.configuration_apply_receipt import ConfigurationApplyReceipt
from ...models.configuration_patch import ConfigurationPatch
from ...models.invalid_configuration_problem_type_0 import InvalidConfigurationProblemType0
from ...models.key_locked_problem_type_0 import KeyLockedProblemType0
from ...models.key_owned_by_file_problem_type_0 import KeyOwnedByFileProblemType0
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: ConfigurationPatch,
    idempotency_key: UUID,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = str(idempotency_key)

    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/config".format(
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
) -> (
    ApprovalRequiredProblem
    | KeyLockedProblemType0
    | KeyOwnedByFileProblemType0
    | RequestIdConflictProblem
    | ConfigurationApplyReceipt
    | InvalidConfigurationProblemType0
    | Problem
):
    if response.status_code == 200:
        response_200 = ConfigurationApplyReceipt.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Problem.from_dict(response.json())

        return response_404

    if response.status_code == 409:

        def _parse_response_409(
            data: object,
        ) -> (
            ApprovalRequiredProblem
            | KeyLockedProblemType0
            | KeyOwnedByFileProblemType0
            | RequestIdConflictProblem
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_key_owned_by_file_problem_type_0 = (
                    KeyOwnedByFileProblemType0.from_dict(data)
                )

                return componentsschemas_key_owned_by_file_problem_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_key_locked_problem_type_0 = KeyLockedProblemType0.from_dict(data)

                return componentsschemas_key_locked_problem_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_configuration_apply_conflict_type_1 = (
                    ApprovalRequiredProblem.from_dict(data)
                )

                return componentsschemas_configuration_apply_conflict_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_configuration_apply_conflict_type_2 = (
                RequestIdConflictProblem.from_dict(data)
            )

            return componentsschemas_configuration_apply_conflict_type_2

        response_409 = _parse_response_409(response.json())

        return response_409

    if response.status_code == 412:
        response_412 = Problem.from_dict(response.json())

        return response_412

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

    if response.status_code == 428:
        response_428 = Problem.from_dict(response.json())

        return response_428

    if response.status_code == 503:
        response_503 = Problem.from_dict(response.json())

        return response_503

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ApprovalRequiredProblem
    | KeyLockedProblemType0
    | KeyOwnedByFileProblemType0
    | RequestIdConflictProblem
    | ConfigurationApplyReceipt
    | InvalidConfigurationProblemType0
    | Problem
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
    body: ConfigurationPatch,
    idempotency_key: UUID,
    if_match: str,
) -> Response[
    ApprovalRequiredProblem
    | KeyLockedProblemType0
    | KeyOwnedByFileProblemType0
    | RequestIdConflictProblem
    | ConfigurationApplyReceipt
    | InvalidConfigurationProblemType0
    | Problem
]:
    """Set or clear repository configuration overrides

     Takes a set map and an unset list. Supply the exact quoted configuration revision in If-Match and a
    request UUID in Idempotency-Key. An authorized retry returns the original revision. A sensitive
    change returns an approval link (409), and a stale revision returns 412. Ordinary settings require
    no private beta admission. Changing `scheduled_reviews` requires a browser session as one of the
    customer's own organization administrators (leaving it unchanged needs no admission; a direct
    `scheduled_reviews` patch enforces this check even when unchanged). An otherwise authorized caller
    gets 403 with the problem code `private_beta_required` (distinct from `scope_required`, approval and
    revision failures) if the organization lacks admission to the Scheduled scans private beta when
    adding, enabling or editing entries in `scheduled_reviews` (disabling or removing saved entries
    needs no admission), to the Fixes private beta when turning on `fix_prompt_in_comments` (retaining
    an already-on value or turning it off needs no admission), to the private beta Workspace lists as
    Merge request automation for GitLab organizations and PR automation for GitHub.com and GitHub
    Enterprise Server organizations when newly setting `pull_request_description` to `PLACEHOLDER` or
    enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or `issue_enrichment` (retaining a
    saved value, setting `OFF` or clearing the override needs no admission), or to the External context
    private beta when adding new pins in `document_pins` (retaining existing pins by ID or removing
    saved pins needs no admission). An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        idempotency_key (UUID):
        if_match (str):
        body (ConfigurationPatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequiredProblem | KeyLockedProblemType0 | KeyOwnedByFileProblemType0 | RequestIdConflictProblem | ConfigurationApplyReceipt | InvalidConfigurationProblemType0 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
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
    body: ConfigurationPatch,
    idempotency_key: UUID,
    if_match: str,
) -> (
    ApprovalRequiredProblem
    | KeyLockedProblemType0
    | KeyOwnedByFileProblemType0
    | RequestIdConflictProblem
    | ConfigurationApplyReceipt
    | InvalidConfigurationProblemType0
    | Problem
    | None
):
    """Set or clear repository configuration overrides

     Takes a set map and an unset list. Supply the exact quoted configuration revision in If-Match and a
    request UUID in Idempotency-Key. An authorized retry returns the original revision. A sensitive
    change returns an approval link (409), and a stale revision returns 412. Ordinary settings require
    no private beta admission. Changing `scheduled_reviews` requires a browser session as one of the
    customer's own organization administrators (leaving it unchanged needs no admission; a direct
    `scheduled_reviews` patch enforces this check even when unchanged). An otherwise authorized caller
    gets 403 with the problem code `private_beta_required` (distinct from `scope_required`, approval and
    revision failures) if the organization lacks admission to the Scheduled scans private beta when
    adding, enabling or editing entries in `scheduled_reviews` (disabling or removing saved entries
    needs no admission), to the Fixes private beta when turning on `fix_prompt_in_comments` (retaining
    an already-on value or turning it off needs no admission), to the private beta Workspace lists as
    Merge request automation for GitLab organizations and PR automation for GitHub.com and GitHub
    Enterprise Server organizations when newly setting `pull_request_description` to `PLACEHOLDER` or
    enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or `issue_enrichment` (retaining a
    saved value, setting `OFF` or clearing the override needs no admission), or to the External context
    private beta when adding new pins in `document_pins` (retaining existing pins by ID or removing
    saved pins needs no admission). An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        idempotency_key (UUID):
        if_match (str):
        body (ConfigurationPatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequiredProblem | KeyLockedProblemType0 | KeyOwnedByFileProblemType0 | RequestIdConflictProblem | ConfigurationApplyReceipt | InvalidConfigurationProblemType0 | Problem
    """

    return sync_detailed(
        org_id=org_id,
        repo_id=repo_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfigurationPatch,
    idempotency_key: UUID,
    if_match: str,
) -> Response[
    ApprovalRequiredProblem
    | KeyLockedProblemType0
    | KeyOwnedByFileProblemType0
    | RequestIdConflictProblem
    | ConfigurationApplyReceipt
    | InvalidConfigurationProblemType0
    | Problem
]:
    """Set or clear repository configuration overrides

     Takes a set map and an unset list. Supply the exact quoted configuration revision in If-Match and a
    request UUID in Idempotency-Key. An authorized retry returns the original revision. A sensitive
    change returns an approval link (409), and a stale revision returns 412. Ordinary settings require
    no private beta admission. Changing `scheduled_reviews` requires a browser session as one of the
    customer's own organization administrators (leaving it unchanged needs no admission; a direct
    `scheduled_reviews` patch enforces this check even when unchanged). An otherwise authorized caller
    gets 403 with the problem code `private_beta_required` (distinct from `scope_required`, approval and
    revision failures) if the organization lacks admission to the Scheduled scans private beta when
    adding, enabling or editing entries in `scheduled_reviews` (disabling or removing saved entries
    needs no admission), to the Fixes private beta when turning on `fix_prompt_in_comments` (retaining
    an already-on value or turning it off needs no admission), to the private beta Workspace lists as
    Merge request automation for GitLab organizations and PR automation for GitHub.com and GitHub
    Enterprise Server organizations when newly setting `pull_request_description` to `PLACEHOLDER` or
    enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or `issue_enrichment` (retaining a
    saved value, setting `OFF` or clearing the override needs no admission), or to the External context
    private beta when adding new pins in `document_pins` (retaining existing pins by ID or removing
    saved pins needs no admission). An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        idempotency_key (UUID):
        if_match (str):
        body (ConfigurationPatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequiredProblem | KeyLockedProblemType0 | KeyOwnedByFileProblemType0 | RequestIdConflictProblem | ConfigurationApplyReceipt | InvalidConfigurationProblemType0 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        repo_id=repo_id,
        body=body,
        idempotency_key=idempotency_key,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    repo_id: UUID,
    *,
    client: AuthenticatedClient,
    body: ConfigurationPatch,
    idempotency_key: UUID,
    if_match: str,
) -> (
    ApprovalRequiredProblem
    | KeyLockedProblemType0
    | KeyOwnedByFileProblemType0
    | RequestIdConflictProblem
    | ConfigurationApplyReceipt
    | InvalidConfigurationProblemType0
    | Problem
    | None
):
    """Set or clear repository configuration overrides

     Takes a set map and an unset list. Supply the exact quoted configuration revision in If-Match and a
    request UUID in Idempotency-Key. An authorized retry returns the original revision. A sensitive
    change returns an approval link (409), and a stale revision returns 412. Ordinary settings require
    no private beta admission. Changing `scheduled_reviews` requires a browser session as one of the
    customer's own organization administrators (leaving it unchanged needs no admission; a direct
    `scheduled_reviews` patch enforces this check even when unchanged). An otherwise authorized caller
    gets 403 with the problem code `private_beta_required` (distinct from `scope_required`, approval and
    revision failures) if the organization lacks admission to the Scheduled scans private beta when
    adding, enabling or editing entries in `scheduled_reviews` (disabling or removing saved entries
    needs no admission), to the Fixes private beta when turning on `fix_prompt_in_comments` (retaining
    an already-on value or turning it off needs no admission), to the private beta Workspace lists as
    Merge request automation for GitLab organizations and PR automation for GitHub.com and GitHub
    Enterprise Server organizations when newly setting `pull_request_description` to `PLACEHOLDER` or
    enabling `path_labels`, `reviewer_routing`, `post_merge_actions` or `issue_enrichment` (retaining a
    saved value, setting `OFF` or clearing the override needs no admission), or to the External context
    private beta when adding new pins in `document_pins` (retaining existing pins by ID or removing
    saved pins needs no admission). An organization administrator can open Settings → Workspace →
    General & Notifications → Private beta, select Show features in private beta if the list is
    collapsed, then select Request access for the matching feature.

    Args:
        org_id (UUID):
        repo_id (UUID):
        idempotency_key (UUID):
        if_match (str):
        body (ConfigurationPatch):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequiredProblem | KeyLockedProblemType0 | KeyOwnedByFileProblemType0 | RequestIdConflictProblem | ConfigurationApplyReceipt | InvalidConfigurationProblemType0 | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
            if_match=if_match,
        )
    ).parsed
