from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.gate_requirement_kind import GateRequirementKind
from ...models.gate_requirement_policy import GateRequirementPolicy
from ...models.problem import Problem
from ...models.set_gate_requirement_policy import SetGateRequirementPolicy
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    kind: GateRequirementKind,
    *,
    body: SetGateRequirementPolicy,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v2/orgs/{org_id}/environments/{env_id}/delivery-targets/{target_id}/gate-requirement-policies/{kind}".format(
            org_id=quote(str(org_id), safe=""),
            env_id=quote(str(env_id), safe=""),
            target_id=quote(str(target_id), safe=""),
            kind=quote(str(kind), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GateRequirementPolicy | Problem:
    if response.status_code == 200:
        response_200 = GateRequirementPolicy.from_dict(response.json())

        return response_200

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[GateRequirementPolicy | Problem]:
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
    kind: GateRequirementKind,
    *,
    client: AuthenticatedClient,
    body: SetGateRequirementPolicy,
) -> Response[GateRequirementPolicy | Problem]:
    """Set a delivery target gate requirement policy

     Choose whether a confirmed gate requirement kind advises or holds a delivery target's gates.
    Requires a full browser session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        kind (GateRequirementKind): A requirement's form, which its policy is set for.
        body (SetGateRequirementPolicy): A kind's new action.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GateRequirementPolicy | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        kind=kind,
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
    kind: GateRequirementKind,
    *,
    client: AuthenticatedClient,
    body: SetGateRequirementPolicy,
) -> GateRequirementPolicy | Problem | None:
    """Set a delivery target gate requirement policy

     Choose whether a confirmed gate requirement kind advises or holds a delivery target's gates.
    Requires a full browser session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        kind (GateRequirementKind): A requirement's form, which its policy is set for.
        body (SetGateRequirementPolicy): A kind's new action.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GateRequirementPolicy | Problem
    """

    return sync_detailed(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        kind=kind,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    kind: GateRequirementKind,
    *,
    client: AuthenticatedClient,
    body: SetGateRequirementPolicy,
) -> Response[GateRequirementPolicy | Problem]:
    """Set a delivery target gate requirement policy

     Choose whether a confirmed gate requirement kind advises or holds a delivery target's gates.
    Requires a full browser session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        kind (GateRequirementKind): A requirement's form, which its policy is set for.
        body (SetGateRequirementPolicy): A kind's new action.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GateRequirementPolicy | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        env_id=env_id,
        target_id=target_id,
        kind=kind,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    env_id: UUID,
    target_id: UUID,
    kind: GateRequirementKind,
    *,
    client: AuthenticatedClient,
    body: SetGateRequirementPolicy,
) -> GateRequirementPolicy | Problem | None:
    """Set a delivery target gate requirement policy

     Choose whether a confirmed gate requirement kind advises or holds a delivery target's gates.
    Requires a full browser session for a repository writer on GitHub or a root group Owner on GitLab.

    Args:
        org_id (UUID):
        env_id (UUID):
        target_id (UUID):
        kind (GateRequirementKind): A requirement's form, which its policy is set for.
        body (SetGateRequirementPolicy): A kind's new action.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GateRequirementPolicy | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            env_id=env_id,
            target_id=target_id,
            kind=kind,
            client=client,
            body=body,
        )
    ).parsed
