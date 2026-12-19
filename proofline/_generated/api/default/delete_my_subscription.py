from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.deleted_personal_subscription import DeletedPersonalSubscription
from ...models.personal_subscription_problem import PersonalSubscriptionProblem
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    subject: str,
    *,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/me/orgs/{org_id}/subscriptions/{subject}".format(
            org_id=quote(str(org_id), safe=""),
            subject=quote(str(subject), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem:
    if response.status_code == 200:
        response_200 = DeletedPersonalSubscription.from_dict(response.json())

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
) -> Response[DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem]:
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
    if_match: str,
) -> Response[DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem]:
    """Stop following a repository or environment

     Removes the caller's saved subscription for one subject, named `repository:{id}` or
    `environment:{id}`, returning it to the default `PARTICIPATING` behavior without changing any other
    subject. Send the listed subscription's quoted `revision` as `If-Match`; a missing header is
    `precondition_required` and a stale one `revision_mismatch`. Unreadable repositories, removed
    environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        subject=subject,
        if_match=if_match,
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
    if_match: str,
) -> DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem | None:
    """Stop following a repository or environment

     Removes the caller's saved subscription for one subject, named `repository:{id}` or
    `environment:{id}`, returning it to the default `PARTICIPATING` behavior without changing any other
    subject. Send the listed subscription's quoted `revision` as `If-Match`; a missing header is
    `precondition_required` and a stale one `revision_mismatch`. Unreadable repositories, removed
    environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem
    """

    return sync_detailed(
        org_id=org_id,
        subject=subject,
        client=client,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    subject: str,
    *,
    client: AuthenticatedClient,
    if_match: str,
) -> Response[DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem]:
    """Stop following a repository or environment

     Removes the caller's saved subscription for one subject, named `repository:{id}` or
    `environment:{id}`, returning it to the default `PARTICIPATING` behavior without changing any other
    subject. Send the listed subscription's quoted `revision` as `If-Match`; a missing header is
    `precondition_required` and a stale one `revision_mismatch`. Unreadable repositories, removed
    environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        subject=subject,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    subject: str,
    *,
    client: AuthenticatedClient,
    if_match: str,
) -> DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem | None:
    """Stop following a repository or environment

     Removes the caller's saved subscription for one subject, named `repository:{id}` or
    `environment:{id}`, returning it to the default `PARTICIPATING` behavior without changing any other
    subject. Send the listed subscription's quoted `revision` as `If-Match`; a missing header is
    `precondition_required` and a stale one `revision_mismatch`. Unreadable repositories, removed
    environments and subjects in another organization return `not_found`.

    Args:
        org_id (UUID):
        subject (str): The followed subject: `repository:{id}` or `environment:{id}`.
        if_match (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedPersonalSubscription | PersonalSubscriptionProblem | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            subject=subject,
            client=client,
            if_match=if_match,
        )
    ).parsed
