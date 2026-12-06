from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.approval_required_problem import ApprovalRequiredProblem
from ...models.closed_proposal_problem_type_0 import ClosedProposalProblemType0
from ...models.closed_proposal_problem_type_1 import ClosedProposalProblemType1
from ...models.disconnect_connection_request_type_0 import DisconnectConnectionRequestType0
from ...models.disconnect_connection_request_type_1 import DisconnectConnectionRequestType1
from ...models.disconnect_connection_request_type_2 import DisconnectConnectionRequestType2
from ...models.disconnect_connection_request_type_3 import DisconnectConnectionRequestType3
from ...models.disconnect_connection_request_type_4 import DisconnectConnectionRequestType4
from ...models.disconnect_receipt_type_0 import DisconnectReceiptType0
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    connection_id: UUID,
    *,
    body: DisconnectConnectionRequestType0
    | DisconnectConnectionRequestType1
    | DisconnectConnectionRequestType2
    | DisconnectConnectionRequestType3
    | DisconnectConnectionRequestType4,
    idempotency_key: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = str(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/v2/orgs/{org_id}/connections/{connection_id}".format(
            org_id=quote(str(org_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    if isinstance(body, DisconnectConnectionRequestType0):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, DisconnectConnectionRequestType1):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, DisconnectConnectionRequestType2):
        _kwargs["json"] = body.to_dict()
    elif isinstance(body, DisconnectConnectionRequestType3):
        _kwargs["json"] = body.to_dict()
    else:
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> (
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | DisconnectReceiptType0
    | Problem
):
    if response.status_code == 200:

        def _parse_response_200(data: object) -> DisconnectReceiptType0:
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_disconnect_receipt_type_0 = DisconnectReceiptType0.from_dict(data)

            return componentsschemas_disconnect_receipt_type_0

        response_200 = _parse_response_200(response.json())

        return response_200

    if response.status_code == 409:

        def _parse_response_409(
            data: object,
        ) -> (
            ApprovalRequiredProblem
            | ClosedProposalProblemType0
            | ClosedProposalProblemType1
            | RequestIdConflictProblem
        ):
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_disconnect_conflict_type_0 = ApprovalRequiredProblem.from_dict(
                    data
                )

                return componentsschemas_disconnect_conflict_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_disconnect_conflict_type_1 = RequestIdConflictProblem.from_dict(
                    data
                )

                return componentsschemas_disconnect_conflict_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_closed_proposal_problem_type_0 = (
                    ClosedProposalProblemType0.from_dict(data)
                )

                return componentsschemas_closed_proposal_problem_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_closed_proposal_problem_type_1 = ClosedProposalProblemType1.from_dict(
                data
            )

            return componentsschemas_closed_proposal_problem_type_1

        response_409 = _parse_response_409(response.json())

        return response_409

    response_default = Problem.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | DisconnectReceiptType0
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
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DisconnectConnectionRequestType0
    | DisconnectConnectionRequestType1
    | DisconnectConnectionRequestType2
    | DisconnectConnectionRequestType3
    | DisconnectConnectionRequestType4,
    idempotency_key: UUID,
) -> Response[
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | DisconnectReceiptType0
    | Problem
]:
    """Request approval to disconnect a provider connection

     Request cloud_trust approval for AWS, GCP evidence or Azure, or integration_trust approval for
    shared Slack or Sentry. The connection ID selects the recorded target in this organization. A
    pending request returns an approval link. Repeat the same request after approval to retrieve the
    disconnect receipt. AWS requires the removal preview name and acknowledgement that the customer
    cleans up the role.

    Args:
        org_id (UUID): Organization in which the caller may propose the disconnect.
        connection_id (UUID): Recorded connection ID, or the shared installation ID for Slack.
        idempotency_key (UUID):
        body (DisconnectConnectionRequestType0 | DisconnectConnectionRequestType1 |
            DisconnectConnectionRequestType2 | DisconnectConnectionRequestType3 |
            DisconnectConnectionRequestType4): The provider must match the recorded target. AWS also
            needs the confirmations
             required by its existing removal preview.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | DisconnectReceiptType0 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DisconnectConnectionRequestType0
    | DisconnectConnectionRequestType1
    | DisconnectConnectionRequestType2
    | DisconnectConnectionRequestType3
    | DisconnectConnectionRequestType4,
    idempotency_key: UUID,
) -> (
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | DisconnectReceiptType0
    | Problem
    | None
):
    """Request approval to disconnect a provider connection

     Request cloud_trust approval for AWS, GCP evidence or Azure, or integration_trust approval for
    shared Slack or Sentry. The connection ID selects the recorded target in this organization. A
    pending request returns an approval link. Repeat the same request after approval to retrieve the
    disconnect receipt. AWS requires the removal preview name and acknowledgement that the customer
    cleans up the role.

    Args:
        org_id (UUID): Organization in which the caller may propose the disconnect.
        connection_id (UUID): Recorded connection ID, or the shared installation ID for Slack.
        idempotency_key (UUID):
        body (DisconnectConnectionRequestType0 | DisconnectConnectionRequestType1 |
            DisconnectConnectionRequestType2 | DisconnectConnectionRequestType3 |
            DisconnectConnectionRequestType4): The provider must match the recorded target. AWS also
            needs the confirmations
             required by its existing removal preview.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | DisconnectReceiptType0 | Problem
    """

    return sync_detailed(
        org_id=org_id,
        connection_id=connection_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DisconnectConnectionRequestType0
    | DisconnectConnectionRequestType1
    | DisconnectConnectionRequestType2
    | DisconnectConnectionRequestType3
    | DisconnectConnectionRequestType4,
    idempotency_key: UUID,
) -> Response[
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | DisconnectReceiptType0
    | Problem
]:
    """Request approval to disconnect a provider connection

     Request cloud_trust approval for AWS, GCP evidence or Azure, or integration_trust approval for
    shared Slack or Sentry. The connection ID selects the recorded target in this organization. A
    pending request returns an approval link. Repeat the same request after approval to retrieve the
    disconnect receipt. AWS requires the removal preview name and acknowledgement that the customer
    cleans up the role.

    Args:
        org_id (UUID): Organization in which the caller may propose the disconnect.
        connection_id (UUID): Recorded connection ID, or the shared installation ID for Slack.
        idempotency_key (UUID):
        body (DisconnectConnectionRequestType0 | DisconnectConnectionRequestType1 |
            DisconnectConnectionRequestType2 | DisconnectConnectionRequestType3 |
            DisconnectConnectionRequestType4): The provider must match the recorded target. AWS also
            needs the confirmations
             required by its existing removal preview.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | DisconnectReceiptType0 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        connection_id=connection_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    connection_id: UUID,
    *,
    client: AuthenticatedClient,
    body: DisconnectConnectionRequestType0
    | DisconnectConnectionRequestType1
    | DisconnectConnectionRequestType2
    | DisconnectConnectionRequestType3
    | DisconnectConnectionRequestType4,
    idempotency_key: UUID,
) -> (
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | DisconnectReceiptType0
    | Problem
    | None
):
    """Request approval to disconnect a provider connection

     Request cloud_trust approval for AWS, GCP evidence or Azure, or integration_trust approval for
    shared Slack or Sentry. The connection ID selects the recorded target in this organization. A
    pending request returns an approval link. Repeat the same request after approval to retrieve the
    disconnect receipt. AWS requires the removal preview name and acknowledgement that the customer
    cleans up the role.

    Args:
        org_id (UUID): Organization in which the caller may propose the disconnect.
        connection_id (UUID): Recorded connection ID, or the shared installation ID for Slack.
        idempotency_key (UUID):
        body (DisconnectConnectionRequestType0 | DisconnectConnectionRequestType1 |
            DisconnectConnectionRequestType2 | DisconnectConnectionRequestType3 |
            DisconnectConnectionRequestType4): The provider must match the recorded target. AWS also
            needs the confirmations
             required by its existing removal preview.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | DisconnectReceiptType0 | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            connection_id=connection_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
