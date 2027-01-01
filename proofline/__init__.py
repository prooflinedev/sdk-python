"""Typed clients for the bearer-authorized Proofline review API."""

from collections.abc import Mapping
from typing import Any

from pydantic import SecretStr

from ._generated import models
from ._generated.models import (
    AgentSession,
    AgentVendor,
    AnswerSetupQuestion,
    AskCodebase,
    CommitReviewRequest,
    CommitReviewResponse,
    ConfigurationPlan,
    ConfigurationPlanMethod,
    ConfigurationPlanRequest,
    ConfigurationPlanRequestInput,
    CoverageUploadRequest,
    CoverageUploadResponse,
    CreateAwsRequest,
    CustomerAssessmentDetail,
    CustomerFinding,
    CustomerReviewDetail,
    DeliveryStallThresholdRequest,
    DeliveryTargetMappingRequest,
    EnterpriseConfigurationPlanRequest,
    EnterpriseConfigurationPlanRequestInput,
    FileReviewRequest,
    FileReviewResponse,
    LearningDecisionAction,
    LearningDecisionRequest,
    NotificationDefaultPatch,
    PatchReviewRequest,
    PatchReviewResponse,
    PatchTriggerSource,
    PersonalSubscriptionUpdate,
    PlanMethod,
    PostgresCatalogBindingRequest,
    PostgresCatalogBindingSettings,
    ProposeChange,
    RecheckRequest,
    RecordSetupPlanPullRequest,
    ReportSetupPlanResult,
    RepositoryGuidance,
    RepositoryNames,
    RerunResponse,
    ReviewPage,
    RunNowMode,
    RunNowRequest,
    RunNowResponse,
    ScanRequestBody,
    ScanResponse,
    SecretValue,
    SendSetupMessage,
    SetSetupDeploymentTargetRequest,
    SetupDeploymentTargetKind,
    SetupPlanAgentResult,
    StartSession,
    StopResponse,
    StoredSecret,
    SubmitSetupPlan,
    UploadedReport,
    ValidateRepositoryConfiguration,
    VerificationProvider,
    VerifyConnectionRequest,
)
from ._transport import VERSION as __version__
from ._transport import (
    ConfigurationProblem,
    NotModified,
    ProoflineError,
    RevisionResponse,
    RunNowRefusal,
)
from .client import AsyncProoflineClient, ProoflineClient, ReviewFilters
from .exports import ExportDataset, ExportFormat, ExportGroupBy, ExportPage
from .knowledge import KnowledgeResult, WalkthroughResult
from .notifications import NotificationDefaultUpdate, NotificationKind
from .outcomes import AssessmentGap, CheckGap, ReviewOutcome
from .walkthrough import render_walkthrough_markdown


class SetupPlanItem:
    """Parse a plan item into the connection or environment model for SubmitSetupPlan."""

    @staticmethod
    def from_dict(
        item: Mapping[str, Any],
    ) -> models.SetupPlanItemType0 | models.SetupPlanItemType1:
        match item.get("kind"):
            case "connection":
                return models.SetupPlanItemType0.from_dict(item)
            case "environment":
                return models.SetupPlanItemType1.from_dict(item)
            case _:
                raise ValueError("A setup plan item must be a connection or environment.")


__all__ = [
    "AgentSession",
    "AgentVendor",
    "AnswerSetupQuestion",
    "AskCodebase",
    "AssessmentGap",
    "AsyncProoflineClient",
    "CheckGap",
    "CommitReviewRequest",
    "CommitReviewResponse",
    "ConfigurationPlan",
    "ConfigurationPlanMethod",
    "ConfigurationPlanRequest",
    "ConfigurationPlanRequestInput",
    "ConfigurationProblem",
    "CoverageUploadRequest",
    "CoverageUploadResponse",
    "CreateAwsRequest",
    "CustomerAssessmentDetail",
    "CustomerFinding",
    "CustomerReviewDetail",
    "DeliveryStallThresholdRequest",
    "DeliveryTargetMappingRequest",
    "EnterpriseConfigurationPlanRequest",
    "EnterpriseConfigurationPlanRequestInput",
    "ExportDataset",
    "ExportFormat",
    "ExportGroupBy",
    "ExportPage",
    "FileReviewRequest",
    "FileReviewResponse",
    "KnowledgeResult",
    "LearningDecisionAction",
    "LearningDecisionRequest",
    "NotModified",
    "NotificationDefaultPatch",
    "NotificationDefaultUpdate",
    "NotificationKind",
    "PatchReviewRequest",
    "PatchReviewResponse",
    "PatchTriggerSource",
    "PersonalSubscriptionUpdate",
    "PlanMethod",
    "PostgresCatalogBindingRequest",
    "PostgresCatalogBindingSettings",
    "ProoflineClient",
    "ProoflineError",
    "ProposeChange",
    "RecheckRequest",
    "RecordSetupPlanPullRequest",
    "ReportSetupPlanResult",
    "RepositoryGuidance",
    "RepositoryNames",
    "RerunResponse",
    "ReviewFilters",
    "ReviewOutcome",
    "ReviewPage",
    "RevisionResponse",
    "RunNowMode",
    "RunNowRefusal",
    "RunNowRequest",
    "RunNowResponse",
    "ScanRequestBody",
    "ScanResponse",
    "SecretStr",
    "SecretValue",
    "SendSetupMessage",
    "SetSetupDeploymentTargetRequest",
    "SetupDeploymentTargetKind",
    "SetupPlanAgentResult",
    "SetupPlanItem",
    "StartSession",
    "StopResponse",
    "StoredSecret",
    "SubmitSetupPlan",
    "UploadedReport",
    "ValidateRepositoryConfiguration",
    "VerificationProvider",
    "VerifyConnectionRequest",
    "WalkthroughResult",
    "__version__",
    "models",
    "render_walkthrough_markdown",
]
