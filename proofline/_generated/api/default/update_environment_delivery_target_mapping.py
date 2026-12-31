from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.delivery_configuration_v2 import DeliveryConfigurationV2
from ...models.delivery_target_mapping_request import DeliveryTargetMappingRequest
from ...models.problem import Problem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    *,
    body: DeliveryTargetMappingRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-configuration/targets/{target_id}".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            target_id=quote(str(target_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DeliveryConfigurationV2 | Problem:
    if response.status_code == 200:
        response_200 = DeliveryConfigurationV2.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[DeliveryConfigurationV2 | Problem]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeliveryTargetMappingRequest,
) -> Response[DeliveryConfigurationV2 | Problem]:
    """Correct one delivery target's GitHub Actions mapping

     Corrects which GitHub Environment one delivery target observes, or sets the target to workflow runs
    only, and appends a new delivery-configuration revision. Every other target, provider binding,
    evidence adapter, runtime adapter and deployment task service is carried over. Reviews of the
    corrected target then open on GitHub's deployment-protection request. Send the revision you read as
    expected_revision; another current revision receives HTTP 409. A mapping the target already has
    returns the current snapshot and appends nothing. A target whose names you cannot see receives HTTP
    403. Requires `MANAGE_REVIEW_SETTINGS`; a bearer needs unrestricted org:configure and an approving
    administrator session that is still current.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery configuration holds the target.
        target_id (UUID): Delivery target to correct, from the delivery configuration's
            `delivery_targets`.
        body (DeliveryTargetMappingRequest): The corrected GitHub Actions mapping of one delivery
            target.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryConfigurationV2 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeliveryTargetMappingRequest,
) -> DeliveryConfigurationV2 | Problem | None:
    """Correct one delivery target's GitHub Actions mapping

     Corrects which GitHub Environment one delivery target observes, or sets the target to workflow runs
    only, and appends a new delivery-configuration revision. Every other target, provider binding,
    evidence adapter, runtime adapter and deployment task service is carried over. Reviews of the
    corrected target then open on GitHub's deployment-protection request. Send the revision you read as
    expected_revision; another current revision receives HTTP 409. A mapping the target already has
    returns the current snapshot and appends nothing. A target whose names you cannot see receives HTTP
    403. Requires `MANAGE_REVIEW_SETTINGS`; a bearer needs unrestricted org:configure and an approving
    administrator session that is still current.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery configuration holds the target.
        target_id (UUID): Delivery target to correct, from the delivery configuration's
            `delivery_targets`.
        body (DeliveryTargetMappingRequest): The corrected GitHub Actions mapping of one delivery
            target.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryConfigurationV2 | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeliveryTargetMappingRequest,
) -> Response[DeliveryConfigurationV2 | Problem]:
    """Correct one delivery target's GitHub Actions mapping

     Corrects which GitHub Environment one delivery target observes, or sets the target to workflow runs
    only, and appends a new delivery-configuration revision. Every other target, provider binding,
    evidence adapter, runtime adapter and deployment task service is carried over. Reviews of the
    corrected target then open on GitHub's deployment-protection request. Send the revision you read as
    expected_revision; another current revision receives HTTP 409. A mapping the target already has
    returns the current snapshot and appends nothing. A target whose names you cannot see receives HTTP
    403. Requires `MANAGE_REVIEW_SETTINGS`; a bearer needs unrestricted org:configure and an approving
    administrator session that is still current.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery configuration holds the target.
        target_id (UUID): Delivery target to correct, from the delivery configuration's
            `delivery_targets`.
        body (DeliveryTargetMappingRequest): The corrected GitHub Actions mapping of one delivery
            target.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeliveryConfigurationV2 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DeliveryTargetMappingRequest,
) -> DeliveryConfigurationV2 | Problem | None:
    """Correct one delivery target's GitHub Actions mapping

     Corrects which GitHub Environment one delivery target observes, or sets the target to workflow runs
    only, and appends a new delivery-configuration revision. Every other target, provider binding,
    evidence adapter, runtime adapter and deployment task service is carried over. Reviews of the
    corrected target then open on GitHub's deployment-protection request. Send the revision you read as
    expected_revision; another current revision receives HTTP 409. A mapping the target already has
    returns the current snapshot and appends nothing. A target whose names you cannot see receives HTTP
    403. Requires `MANAGE_REVIEW_SETTINGS`; a bearer needs unrestricted org:configure and an approving
    administrator session that is still current.

    Args:
        org_id (UUID): Organization that owns the environment.
        env_id (UUID): Environment whose delivery configuration holds the target.
        target_id (UUID): Delivery target to correct, from the delivery configuration's
            `delivery_targets`.
        body (DeliveryTargetMappingRequest): The corrected GitHub Actions mapping of one delivery
            target.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeliveryConfigurationV2 | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            target_id=target_id,
            client=client,
            body=body,
        )
    ).parsed
