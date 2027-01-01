from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ...client import AuthenticatedClient, Client
from ...models.approval_required_problem import ApprovalRequiredProblem
from ...models.approved_verification_type_0 import ApprovedVerificationType0
from ...models.approved_verification_type_1 import ApprovedVerificationType1
from ...models.approved_verification_type_2 import ApprovedVerificationType2
from ...models.closed_proposal_problem_type_0 import ClosedProposalProblemType0
from ...models.closed_proposal_problem_type_1 import ClosedProposalProblemType1
from ...models.problem import Problem
from ...models.request_id_conflict_problem import RequestIdConflictProblem
from ...models.verify_connection_request import VerifyConnectionRequest
from ...types import Response


def _get_kwargs(
    org_id: UUID,
    *,
    body: VerifyConnectionRequest,
    idempotency_key: UUID,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["Idempotency-Key"] = str(idempotency_key)

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v2/orgs/{org_id}/connections:verify".format(
            org_id=quote(str(org_id), safe=""),
        ),
    }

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
    | ApprovedVerificationType0
    | ApprovedVerificationType1
    | ApprovedVerificationType2
    | Problem
):
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_approved_verification_type_0 = (
                    ApprovedVerificationType0.from_dict(data)
                )

                return componentsschemas_approved_verification_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_approved_verification_type_1 = (
                    ApprovedVerificationType1.from_dict(data)
                )

                return componentsschemas_approved_verification_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_approved_verification_type_2 = ApprovedVerificationType2.from_dict(
                data
            )

            return componentsschemas_approved_verification_type_2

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
                componentsschemas_verification_conflict_type_0 = ApprovalRequiredProblem.from_dict(
                    data
                )

                return componentsschemas_verification_conflict_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_verification_conflict_type_1 = RequestIdConflictProblem.from_dict(
                    data
                )

                return componentsschemas_verification_conflict_type_1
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
    | ApprovedVerificationType0
    | ApprovedVerificationType1
    | ApprovedVerificationType2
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
    *,
    client: AuthenticatedClient,
    body: VerifyConnectionRequest,
    idempotency_key: UUID,
) -> Response[
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | ApprovedVerificationType0
    | ApprovedVerificationType1
    | ApprovedVerificationType2
    | Problem
]:
    """Request verification of a cloud connection

     Records a cloud_trust approval proposal for an AWS, GCP or Azure connection in this organization.
    Returns the approval link without running the verifier. Browser approval starts it. Repeat the same
    request with the same Idempotency-Key to recover the original proposal, or its result after
    approval.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (VerifyConnectionRequest): The organization comes from the authorized path. The
            provider and ID select
             its recorded connection, which owns all account and credential coordinates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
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
    body: VerifyConnectionRequest,
    idempotency_key: UUID,
) -> (
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | ApprovedVerificationType0
    | ApprovedVerificationType1
    | ApprovedVerificationType2
    | Problem
    | None
):
    """Request verification of a cloud connection

     Records a cloud_trust approval proposal for an AWS, GCP or Azure connection in this organization.
    Returns the approval link without running the verifier. Browser approval starts it. Repeat the same
    request with the same Idempotency-Key to recover the original proposal, or its result after
    approval.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (VerifyConnectionRequest): The organization comes from the authorized path. The
            provider and ID select
             its recorded connection, which owns all account and credential coordinates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2 | Problem
    """

    return sync_detailed(
        org_id=org_id,
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: VerifyConnectionRequest,
    idempotency_key: UUID,
) -> Response[
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | ApprovedVerificationType0
    | ApprovedVerificationType1
    | ApprovedVerificationType2
    | Problem
]:
    """Request verification of a cloud connection

     Records a cloud_trust approval proposal for an AWS, GCP or Azure connection in this organization.
    Returns the approval link without running the verifier. Browser approval starts it. Repeat the same
    request with the same Idempotency-Key to recover the original proposal, or its result after
    approval.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (VerifyConnectionRequest): The organization comes from the authorized path. The
            provider and ID select
             its recorded connection, which owns all account and credential coordinates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2 | Problem]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: UUID,
    *,
    client: AuthenticatedClient,
    body: VerifyConnectionRequest,
    idempotency_key: UUID,
) -> (
    ApprovalRequiredProblem
    | ClosedProposalProblemType0
    | ClosedProposalProblemType1
    | RequestIdConflictProblem
    | ApprovedVerificationType0
    | ApprovedVerificationType1
    | ApprovedVerificationType2
    | Problem
    | None
):
    """Request verification of a cloud connection

     Records a cloud_trust approval proposal for an AWS, GCP or Azure connection in this organization.
    Returns the approval link without running the verifier. Browser approval starts it. Repeat the same
    request with the same Idempotency-Key to recover the original proposal, or its result after
    approval.

    Args:
        org_id (UUID):
        idempotency_key (UUID):
        body (VerifyConnectionRequest): The organization comes from the authorized path. The
            provider and ID select
             its recorded connection, which owns all account and credential coordinates.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApprovalRequiredProblem | ClosedProposalProblemType0 | ClosedProposalProblemType1 | RequestIdConflictProblem | ApprovedVerificationType0 | ApprovedVerificationType1 | ApprovedVerificationType2 | Problem
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
