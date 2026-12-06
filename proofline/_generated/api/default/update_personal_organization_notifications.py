from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.personal_notification_email_patch import PersonalNotificationEmailPatch
from ...models.personal_notification_patch_type_0 import PersonalNotificationPatchType0
from ...models.personal_notification_revision import PersonalNotificationRevision
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
    if_match: str,
    idempotency_key: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    headers["Idempotency-Key"] = str(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/me/orgs/{org_id}/notifications".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    if isinstance(body, PersonalNotificationPatchType0):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> PersonalNotificationRevision | Problem | RequestIdConflictProblem:
    if response.status_code == 200:
        response_200 = PersonalNotificationRevision.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Problem.from_dict(response.json())

        return response_400

    if response.status_code == 409:
        response_409 = RequestIdConflictProblem.from_dict(response.json())

        return response_409

    if response.status_code == 412:
        response_412 = Problem.from_dict(response.json())

        return response_412

    if response.status_code == 428:
        response_428 = Problem.from_dict(response.json())

        return response_428

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[PersonalNotificationRevision | Problem | RequestIdConflictProblem]:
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
    body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
    if_match: str,
    idempotency_key: UUID,
) -> Response[PersonalNotificationRevision | Problem | RequestIdConflictProblem]:
    """Change one personal notification setting

     Change one event and channel, or select an eligible verified email address for this organization. A
    null value restores the default. A CLI sign-in token needs its approving browser session. Send the
    quoted ETag in If-Match and a request UUID in Idempotency-Key. A stale revision returns 412. A retry
    returns the saved revision. Reusing the key with different input or precondition returns 409.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (UUID):
        body (PersonalNotificationEmailPatch | PersonalNotificationPatchType0): Edit one
            notification choice or the address used for this organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalNotificationRevision | Problem | RequestIdConflictProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
    if_match: str,
    idempotency_key: UUID,
) -> PersonalNotificationRevision | Problem | RequestIdConflictProblem | None:
    """Change one personal notification setting

     Change one event and channel, or select an eligible verified email address for this organization. A
    null value restores the default. A CLI sign-in token needs its approving browser session. Send the
    quoted ETag in If-Match and a request UUID in Idempotency-Key. A stale revision returns 412. A retry
    returns the saved revision. Reusing the key with different input or precondition returns 409.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (UUID):
        body (PersonalNotificationEmailPatch | PersonalNotificationPatchType0): Edit one
            notification choice or the address used for this organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalNotificationRevision | Problem | RequestIdConflictProblem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
    if_match: str,
    idempotency_key: UUID,
) -> Response[PersonalNotificationRevision | Problem | RequestIdConflictProblem]:
    """Change one personal notification setting

     Change one event and channel, or select an eligible verified email address for this organization. A
    null value restores the default. A CLI sign-in token needs its approving browser session. Send the
    quoted ETag in If-Match and a request UUID in Idempotency-Key. A stale revision returns 412. A retry
    returns the saved revision. Reusing the key with different input or precondition returns 409.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (UUID):
        body (PersonalNotificationEmailPatch | PersonalNotificationPatchType0): Edit one
            notification choice or the address used for this organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[PersonalNotificationRevision | Problem | RequestIdConflictProblem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        if_match=if_match,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: PersonalNotificationEmailPatch | PersonalNotificationPatchType0,
    if_match: str,
    idempotency_key: UUID,
) -> PersonalNotificationRevision | Problem | RequestIdConflictProblem | None:
    """Change one personal notification setting

     Change one event and channel, or select an eligible verified email address for this organization. A
    null value restores the default. A CLI sign-in token needs its approving browser session. Send the
    quoted ETag in If-Match and a request UUID in Idempotency-Key. A stale revision returns 412. A retry
    returns the saved revision. Reusing the key with different input or precondition returns 409.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (UUID):
        body (PersonalNotificationEmailPatch | PersonalNotificationPatchType0): Edit one
            notification choice or the address used for this organization.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        PersonalNotificationRevision | Problem | RequestIdConflictProblem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
            if_match=if_match,
            idempotency_key=idempotency_key,
        )
    ).parsed
