from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.personal_subscription import PersonalSubscription
from ...models.personal_subscription_problem import PersonalSubscriptionProblem
from ...models.personal_subscription_update import PersonalSubscriptionUpdate
from ...models.problem import Problem
from ...types import UNSET, Response, Unset


def _get_kwargs(
    org_id: UUID,
    subject: str,
    *,
    body: PersonalSubscriptionUpdate,
    if_match: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(if_match, Unset):
        headers["If-Match"] = if_match

    if not isinstance(if_none_match, Unset):
        headers["If-None-Match"] = if_none_match

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/me/orgs/{org_id}/subscriptions/{subject}".format(
            org_id=quote(str(org_id), safe=""),
            subject=quote(str(subject), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PersonalSubscription | PersonalSubscriptionProblem | Problem:
    if response.status_code == 200:
        response_200 = PersonalSubscription.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = PersonalSubscriptionProblem.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = PersonalSubscriptionProblem.from_dict(response.json())

        return response_404

    if response.status_code == 412:
        response_412 = PersonalSubscriptionProblem.from_dict(response.json())

        return response_412

    if response.status_code == 428:
        response_428 = PersonalSubscriptionProblem.from_dict(response.json())

        return response_428

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PersonalSubscription | PersonalSubscriptionProblem | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    subject: str,
    *,
    client: AuthenticatedClient,
    body: PersonalSubscriptionUpdate,
    if_match: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[PersonalSubscription | PersonalSubscriptionProblem | Problem]:
    """Set how closely you follow a repository or environment

     Sets the token holder's level for one subject, named `repository:{id}` or `environment:{id}`, to
    `PARTICIPATING`, `ALL_ACTIVITY` or `IGNORE`, and changes no other subject. Send the listed
    subscription's quoted `revision` as `If-Match`, or `If-None-Match: *` for a subject the list does
    not return; a missing header is `precondition_required` and a stale one `revision_mismatch`. A
    `CUSTOM` subscription keeps its kinds until its own subject is edited. A repository subscription
    requires read access to the GitHub repository. GitLab projects, GitHub repositories the holder
    cannot read, removed environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str | Unset):
        if_none_match (str | Unset):
        body (PersonalSubscriptionUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalSubscription | PersonalSubscriptionProblem | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        subject=subject,
        body=body,
        if_match=if_match,
        if_none_match=if_none_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    subject: str,
    *,
    client: AuthenticatedClient,
    body: PersonalSubscriptionUpdate,
    if_match: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> PersonalSubscription | PersonalSubscriptionProblem | Problem | None:
    """Set how closely you follow a repository or environment

     Sets the token holder's level for one subject, named `repository:{id}` or `environment:{id}`, to
    `PARTICIPATING`, `ALL_ACTIVITY` or `IGNORE`, and changes no other subject. Send the listed
    subscription's quoted `revision` as `If-Match`, or `If-None-Match: *` for a subject the list does
    not return; a missing header is `precondition_required` and a stale one `revision_mismatch`. A
    `CUSTOM` subscription keeps its kinds until its own subject is edited. A repository subscription
    requires read access to the GitHub repository. GitLab projects, GitHub repositories the holder
    cannot read, removed environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str | Unset):
        if_none_match (str | Unset):
        body (PersonalSubscriptionUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalSubscription | PersonalSubscriptionProblem | Problem
    """

    return sync_detailed(
        org_id=org_id,
        subject=subject,
        client=client,
        body=body,
        if_match=if_match,
        if_none_match=if_none_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    subject: str,
    *,
    client: AuthenticatedClient,
    body: PersonalSubscriptionUpdate,
    if_match: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> Response[PersonalSubscription | PersonalSubscriptionProblem | Problem]:
    """Set how closely you follow a repository or environment

     Sets the token holder's level for one subject, named `repository:{id}` or `environment:{id}`, to
    `PARTICIPATING`, `ALL_ACTIVITY` or `IGNORE`, and changes no other subject. Send the listed
    subscription's quoted `revision` as `If-Match`, or `If-None-Match: *` for a subject the list does
    not return; a missing header is `precondition_required` and a stale one `revision_mismatch`. A
    `CUSTOM` subscription keeps its kinds until its own subject is edited. A repository subscription
    requires read access to the GitHub repository. GitLab projects, GitHub repositories the holder
    cannot read, removed environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str | Unset):
        if_none_match (str | Unset):
        body (PersonalSubscriptionUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalSubscription | PersonalSubscriptionProblem | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        subject=subject,
        body=body,
        if_match=if_match,
        if_none_match=if_none_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    subject: str,
    *,
    client: AuthenticatedClient,
    body: PersonalSubscriptionUpdate,
    if_match: str | Unset = UNSET,
    if_none_match: str | Unset = UNSET,
) -> PersonalSubscription | PersonalSubscriptionProblem | Problem | None:
    """Set how closely you follow a repository or environment

     Sets the token holder's level for one subject, named `repository:{id}` or `environment:{id}`, to
    `PARTICIPATING`, `ALL_ACTIVITY` or `IGNORE`, and changes no other subject. Send the listed
    subscription's quoted `revision` as `If-Match`, or `If-None-Match: *` for a subject the list does
    not return; a missing header is `precondition_required` and a stale one `revision_mismatch`. A
    `CUSTOM` subscription keeps its kinds until its own subject is edited. A repository subscription
    requires read access to the GitHub repository. GitLab projects, GitHub repositories the holder
    cannot read, removed environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str | Unset):
        if_none_match (str | Unset):
        body (PersonalSubscriptionUpdate):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalSubscription | PersonalSubscriptionProblem | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            subject=subject,
            client=client,
            body=body,
            if_match=if_match,
            if_none_match=if_none_match,
        )
    ).parsed
