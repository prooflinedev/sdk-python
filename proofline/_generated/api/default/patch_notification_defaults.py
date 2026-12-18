from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.notification_default_patch import NotificationDefaultPatch
from ...models.notification_defaults import NotificationDefaults
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: NotificationDefaultPatch,
    if_match: str,
    idempotency_key: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/notification-defaults".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> NotificationDefaults | Problem:
    if response.status_code == 200:
        response_200 = NotificationDefaults.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[NotificationDefaults | Problem]:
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
    body: NotificationDefaultPatch,
    if_match: str,
    idempotency_key: str,
) -> Response[NotificationDefaults | Problem]:
    """Set or clear one inbox notification default

     Sets one kind's inbox default with `enabled` true or false, or clears it with null so the catalog's
    default applies again. Every other default and each member's own choices stay as they are. Send the
    quoted `ETag` of the read as `If-Match` and a client UUID as `Idempotency-Key`. A missing `If-Match`
    is `precondition_required`; defaults changed since the read are `revision_mismatch`. Repeating the
    same patch with the same key within 24 hours returns the first attempt's result and changes nothing;
    the key with a different patch is `request_id_conflict`. Returns the saved defaults and their new
    `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (str):
        body (NotificationDefaultPatch): A change to one kind's inbox default.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationDefaults | Problem]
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
    body: NotificationDefaultPatch,
    if_match: str,
    idempotency_key: str,
) -> NotificationDefaults | Problem | None:
    """Set or clear one inbox notification default

     Sets one kind's inbox default with `enabled` true or false, or clears it with null so the catalog's
    default applies again. Every other default and each member's own choices stay as they are. Send the
    quoted `ETag` of the read as `If-Match` and a client UUID as `Idempotency-Key`. A missing `If-Match`
    is `precondition_required`; defaults changed since the read are `revision_mismatch`. Repeating the
    same patch with the same key within 24 hours returns the first attempt's result and changes nothing;
    the key with a different patch is `request_id_conflict`. Returns the saved defaults and their new
    `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (str):
        body (NotificationDefaultPatch): A change to one kind's inbox default.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationDefaults | Problem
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
    body: NotificationDefaultPatch,
    if_match: str,
    idempotency_key: str,
) -> Response[NotificationDefaults | Problem]:
    """Set or clear one inbox notification default

     Sets one kind's inbox default with `enabled` true or false, or clears it with null so the catalog's
    default applies again. Every other default and each member's own choices stay as they are. Send the
    quoted `ETag` of the read as `If-Match` and a client UUID as `Idempotency-Key`. A missing `If-Match`
    is `precondition_required`; defaults changed since the read are `revision_mismatch`. Repeating the
    same patch with the same key within 24 hours returns the first attempt's result and changes nothing;
    the key with a different patch is `request_id_conflict`. Returns the saved defaults and their new
    `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (str):
        body (NotificationDefaultPatch): A change to one kind's inbox default.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[NotificationDefaults | Problem]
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
    body: NotificationDefaultPatch,
    if_match: str,
    idempotency_key: str,
) -> NotificationDefaults | Problem | None:
    """Set or clear one inbox notification default

     Sets one kind's inbox default with `enabled` true or false, or clears it with null so the catalog's
    default applies again. Every other default and each member's own choices stay as they are. Send the
    quoted `ETag` of the read as `If-Match` and a client UUID as `Idempotency-Key`. A missing `If-Match`
    is `precondition_required`; defaults changed since the read are `revision_mismatch`. Repeating the
    same patch with the same key within 24 hours returns the first attempt's result and changes nothing;
    the key with a different patch is `request_id_conflict`. Returns the saved defaults and their new
    `ETag`. The token holder must be a GitHub organization owner or a GitLab root group Owner.

    Args:
        org_id (UUID):
        if_match (str):
        idempotency_key (str):
        body (NotificationDefaultPatch): A change to one kind's inbox default.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        NotificationDefaults | Problem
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
