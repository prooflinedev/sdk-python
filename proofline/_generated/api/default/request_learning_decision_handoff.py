from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.learning_decision_handoff import LearningDecisionHandoff
from ...models.learning_decision_request import LearningDecisionRequest
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    learning_id: UUID,
    *,
    body: LearningDecisionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/learnings/{learning_id}/decision-handoff".format(
            org_id=quote(str(org_id), safe=""),
            learning_id=quote(str(learning_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> LearningDecisionHandoff | Problem:
    if response.status_code == 200:
        response_200 = LearningDecisionHandoff.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[LearningDecisionHandoff | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    learning_id: UUID,
    *,
    client: AuthenticatedClient,
    body: LearningDecisionRequest,
) -> Response[LearningDecisionHandoff | Problem]:
    """Request browser confirmation for a repository learning

     Returns a confirmation URL, repository, sentence and requested decision. Requesting the link
    requires current repository read access. For GitLab, the caller needs a browser session with their
    own GitLab grant to read the selected project. The link records no decision and opens no pull
    request or merge request. To approve or decline in the browser, the person needs Maintainer or
    higher on the GitLab project, or write access on GitHub or GitHub Enterprise Server. On GitHub, a
    recently signed-in Proofline platform administrator can also decide if the GitHub App has access to
    the repository.

    Args:
        org_id (UUID):
        learning_id (UUID):
        body (LearningDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LearningDecisionHandoff | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        learning_id=learning_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    learning_id: UUID,
    *,
    client: AuthenticatedClient,
    body: LearningDecisionRequest,
) -> LearningDecisionHandoff | Problem | None:
    """Request browser confirmation for a repository learning

     Returns a confirmation URL, repository, sentence and requested decision. Requesting the link
    requires current repository read access. For GitLab, the caller needs a browser session with their
    own GitLab grant to read the selected project. The link records no decision and opens no pull
    request or merge request. To approve or decline in the browser, the person needs Maintainer or
    higher on the GitLab project, or write access on GitHub or GitHub Enterprise Server. On GitHub, a
    recently signed-in Proofline platform administrator can also decide if the GitHub App has access to
    the repository.

    Args:
        org_id (UUID):
        learning_id (UUID):
        body (LearningDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LearningDecisionHandoff | Problem
    """

    return sync_detailed(
        org_id=org_id,
        learning_id=learning_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    learning_id: UUID,
    *,
    client: AuthenticatedClient,
    body: LearningDecisionRequest,
) -> Response[LearningDecisionHandoff | Problem]:
    """Request browser confirmation for a repository learning

     Returns a confirmation URL, repository, sentence and requested decision. Requesting the link
    requires current repository read access. For GitLab, the caller needs a browser session with their
    own GitLab grant to read the selected project. The link records no decision and opens no pull
    request or merge request. To approve or decline in the browser, the person needs Maintainer or
    higher on the GitLab project, or write access on GitHub or GitHub Enterprise Server. On GitHub, a
    recently signed-in Proofline platform administrator can also decide if the GitHub App has access to
    the repository.

    Args:
        org_id (UUID):
        learning_id (UUID):
        body (LearningDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[LearningDecisionHandoff | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        learning_id=learning_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    learning_id: UUID,
    *,
    client: AuthenticatedClient,
    body: LearningDecisionRequest,
) -> LearningDecisionHandoff | Problem | None:
    """Request browser confirmation for a repository learning

     Returns a confirmation URL, repository, sentence and requested decision. Requesting the link
    requires current repository read access. For GitLab, the caller needs a browser session with their
    own GitLab grant to read the selected project. The link records no decision and opens no pull
    request or merge request. To approve or decline in the browser, the person needs Maintainer or
    higher on the GitLab project, or write access on GitHub or GitHub Enterprise Server. On GitHub, a
    recently signed-in Proofline platform administrator can also decide if the GitHub App has access to
    the repository.

    Args:
        org_id (UUID):
        learning_id (UUID):
        body (LearningDecisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        LearningDecisionHandoff | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            learning_id=learning_id,
            client=client,
            body=body,
        )
    ).parsed
