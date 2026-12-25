from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.problem import Problem
from ...models.scorecard_preferences import ScorecardPreferences
from ...models.scorecard_preferences_update_type_1 import ScorecardPreferencesUpdateType1
from ...models.scorecard_preferences_update_type_2 import ScorecardPreferencesUpdateType2
from ...models.scorecard_preferences_update_type_3 import ScorecardPreferencesUpdateType3
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: ScorecardPreferences
    | ScorecardPreferencesUpdateType1
    | ScorecardPreferencesUpdateType2
    | ScorecardPreferencesUpdateType3,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/scorecard-preferences".format(
            org_id=quote(str(org_id), safe=""),
            repo_id=quote(str(repo_id), safe=""),
        ),
    }

    if isinstance(body, ScorecardPreferences):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ScorecardPreferencesUpdateType1):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, ScorecardPreferencesUpdateType2):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Problem | ScorecardPreferences:
    if response.status_code == 200:
        response_200 = ScorecardPreferences.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Problem | ScorecardPreferences]:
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
    body: ScorecardPreferences
    | ScorecardPreferencesUpdateType1
    | ScorecardPreferencesUpdateType2
    | ScorecardPreferencesUpdateType3,
) -> Response[Problem | ScorecardPreferences]:
    """Update repository scorecard preferences

     Updates scorecard display preferences for a repository. Requires a full browser session and current
    repository read access. On GitHub, you must be a repository administrator or a recently
    authenticated organization administrator. On GitLab, you must be a recently authenticated
    organization administrator and a verified root group Owner with access to the selected project. This
    write returns 404 unless the organization is admitted to the private beta. Workspace lists this beta
    as Merge request automation for GitLab and PR automation for GitHub.com and GitHub Enterprise
    Server. An organization administrator can open Settings → Workspace → General & Notifications →
    Private beta. If the list is collapsed, select Show features in private beta. Then select Request
    access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScorecardPreferences | ScorecardPreferencesUpdateType1 |
            ScorecardPreferencesUpdateType2 | ScorecardPreferencesUpdateType3): Send the settings
            together to replace them, or just the control the administrator changed.
             A replacement without `always_post_scorecard_comment` keeps its saved value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ScorecardPreferences]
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
    body: ScorecardPreferences
    | ScorecardPreferencesUpdateType1
    | ScorecardPreferencesUpdateType2
    | ScorecardPreferencesUpdateType3,
) -> Problem | ScorecardPreferences | None:
    """Update repository scorecard preferences

     Updates scorecard display preferences for a repository. Requires a full browser session and current
    repository read access. On GitHub, you must be a repository administrator or a recently
    authenticated organization administrator. On GitLab, you must be a recently authenticated
    organization administrator and a verified root group Owner with access to the selected project. This
    write returns 404 unless the organization is admitted to the private beta. Workspace lists this beta
    as Merge request automation for GitLab and PR automation for GitHub.com and GitHub Enterprise
    Server. An organization administrator can open Settings → Workspace → General & Notifications →
    Private beta. If the list is collapsed, select Show features in private beta. Then select Request
    access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScorecardPreferences | ScorecardPreferencesUpdateType1 |
            ScorecardPreferencesUpdateType2 | ScorecardPreferencesUpdateType3): Send the settings
            together to replace them, or just the control the administrator changed.
             A replacement without `always_post_scorecard_comment` keeps its saved value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ScorecardPreferences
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
    body: ScorecardPreferences
    | ScorecardPreferencesUpdateType1
    | ScorecardPreferencesUpdateType2
    | ScorecardPreferencesUpdateType3,
) -> Response[Problem | ScorecardPreferences]:
    """Update repository scorecard preferences

     Updates scorecard display preferences for a repository. Requires a full browser session and current
    repository read access. On GitHub, you must be a repository administrator or a recently
    authenticated organization administrator. On GitLab, you must be a recently authenticated
    organization administrator and a verified root group Owner with access to the selected project. This
    write returns 404 unless the organization is admitted to the private beta. Workspace lists this beta
    as Merge request automation for GitLab and PR automation for GitHub.com and GitHub Enterprise
    Server. An organization administrator can open Settings → Workspace → General & Notifications →
    Private beta. If the list is collapsed, select Show features in private beta. Then select Request
    access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScorecardPreferences | ScorecardPreferencesUpdateType1 |
            ScorecardPreferencesUpdateType2 | ScorecardPreferencesUpdateType3): Send the settings
            together to replace them, or just the control the administrator changed.
             A replacement without `always_post_scorecard_comment` keeps its saved value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Problem | ScorecardPreferences]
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
    body: ScorecardPreferences
    | ScorecardPreferencesUpdateType1
    | ScorecardPreferencesUpdateType2
    | ScorecardPreferencesUpdateType3,
) -> Problem | ScorecardPreferences | None:
    """Update repository scorecard preferences

     Updates scorecard display preferences for a repository. Requires a full browser session and current
    repository read access. On GitHub, you must be a repository administrator or a recently
    authenticated organization administrator. On GitLab, you must be a recently authenticated
    organization administrator and a verified root group Owner with access to the selected project. This
    write returns 404 unless the organization is admitted to the private beta. Workspace lists this beta
    as Merge request automation for GitLab and PR automation for GitHub.com and GitHub Enterprise
    Server. An organization administrator can open Settings → Workspace → General & Notifications →
    Private beta. If the list is collapsed, select Show features in private beta. Then select Request
    access on the matching row.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (ScorecardPreferences | ScorecardPreferencesUpdateType1 |
            ScorecardPreferencesUpdateType2 | ScorecardPreferencesUpdateType3): Send the settings
            together to replace them, or just the control the administrator changed.
             A replacement without `always_post_scorecard_comment` keeps its saved value.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Problem | ScorecardPreferences
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
