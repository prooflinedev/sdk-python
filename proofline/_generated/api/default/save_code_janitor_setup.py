from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.janitor_current_settings import JanitorCurrentSettings
from ...models.janitor_setup_save import JanitorSetupSave
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    repo_id: UUID,
    *,
    body: JanitorSetupSave,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/repos/{repo_id}/code-janitor/setup".format(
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
) -> JanitorCurrentSettings | Problem:
    if response.status_code == 200:
        response_200 = JanitorCurrentSettings.from_dict(response.json())

        return response_200

    if response.status_code == 403:
        response_403 = Problem.from_dict(response.json())

        return response_403

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[JanitorCurrentSettings | Problem]:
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
    body: JanitorSetupSave,
) -> Response[JanitorCurrentSettings | Problem]:
    """Save a repository's Code Janitor setup

     Applies the answers to a finished survey's suggestions, saves the settings and, unless the mode is
    `off`, starts a pass. Requires a browser session and write access to the repository. Outside live
    mode, a Proofline administrator can also use the App's access. A configured Super Admin signed in
    within 24 hours can use the installed GitHub App instead of personal write access when Slack
    questions are off. Only a repository settings administrator can authorize automatic drafts or test
    judging. A writer can turn Janitor off without changing the judging policy. A newer scan or revision
    returns HTTP 409.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (JanitorSetupSave): One save of the setup page: the answers, the settings and how far
            Janitor may go.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JanitorCurrentSettings | Problem]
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
    body: JanitorSetupSave,
) -> JanitorCurrentSettings | Problem | None:
    """Save a repository's Code Janitor setup

     Applies the answers to a finished survey's suggestions, saves the settings and, unless the mode is
    `off`, starts a pass. Requires a browser session and write access to the repository. Outside live
    mode, a Proofline administrator can also use the App's access. A configured Super Admin signed in
    within 24 hours can use the installed GitHub App instead of personal write access when Slack
    questions are off. Only a repository settings administrator can authorize automatic drafts or test
    judging. A writer can turn Janitor off without changing the judging policy. A newer scan or revision
    returns HTTP 409.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (JanitorSetupSave): One save of the setup page: the answers, the settings and how far
            Janitor may go.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JanitorCurrentSettings | Problem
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
    body: JanitorSetupSave,
) -> Response[JanitorCurrentSettings | Problem]:
    """Save a repository's Code Janitor setup

     Applies the answers to a finished survey's suggestions, saves the settings and, unless the mode is
    `off`, starts a pass. Requires a browser session and write access to the repository. Outside live
    mode, a Proofline administrator can also use the App's access. A configured Super Admin signed in
    within 24 hours can use the installed GitHub App instead of personal write access when Slack
    questions are off. Only a repository settings administrator can authorize automatic drafts or test
    judging. A writer can turn Janitor off without changing the judging policy. A newer scan or revision
    returns HTTP 409.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (JanitorSetupSave): One save of the setup page: the answers, the settings and how far
            Janitor may go.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[JanitorCurrentSettings | Problem]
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
    body: JanitorSetupSave,
) -> JanitorCurrentSettings | Problem | None:
    """Save a repository's Code Janitor setup

     Applies the answers to a finished survey's suggestions, saves the settings and, unless the mode is
    `off`, starts a pass. Requires a browser session and write access to the repository. Outside live
    mode, a Proofline administrator can also use the App's access. A configured Super Admin signed in
    within 24 hours can use the installed GitHub App instead of personal write access when Slack
    questions are off. Only a repository settings administrator can authorize automatic drafts or test
    judging. A writer can turn Janitor off without changing the judging policy. A newer scan or revision
    returns HTTP 409.

    Args:
        org_id (UUID):
        repo_id (UUID):
        body (JanitorSetupSave): One save of the setup page: the answers, the settings and how far
            Janitor may go.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        JanitorCurrentSettings | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            repo_id=repo_id,
            client=client,
            body=body,
        )
    ).parsed
