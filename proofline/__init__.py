"""Typed clients for the bearer-authorized Proofline review API."""

from pydantic import SecretStr

from ._generated import models
from ._generated.models import (
    AgentSession,
    AgentVendor,
    CommitReviewRequest,
    CommitReviewResponse,
    CoverageUploadRequest,
    CoverageUploadResponse,
    CustomerAssessmentDetail,
    CustomerFinding,
    CustomerReviewDetail,
    FileReviewRequest,
    FileReviewResponse,
    PatchReviewRequest,
    PatchReviewResponse,
    PatchTriggerSource,
    RepositoryGuidance,
    RepositoryNames,
    RerunResponse,
    ReviewPage,
    RunNowMode,
    RunNowRequest,
    RunNowResponse,
    ScanRequestBody,
    ScanResponse,
    StartSession,
    StopResponse,
    UploadedReport,
)
from ._transport import VERSION as __version__
from ._transport import ConfigurationProblem, ProoflineError, RevisionResponse, RunNowRefusal
from .client import AsyncProoflineClient, ProoflineClient, ReviewFilters
from .codequality import review_codequality
from .exports import ExportDataset, ExportFormat, ExportPage
from .knowledge import KnowledgeResult
from .outcomes import AssessmentGap, CheckGap, ReviewOutcome

__all__ = [
    "AgentSession",
    "AgentVendor",
    "AssessmentGap",
    "AsyncProoflineClient",
    "CheckGap",
    "CommitReviewRequest",
    "CommitReviewResponse",
    "ConfigurationProblem",
    "CoverageUploadRequest",
    "CoverageUploadResponse",
    "CustomerAssessmentDetail",
    "CustomerFinding",
    "CustomerReviewDetail",
    "ExportDataset",
    "ExportFormat",
    "ExportPage",
    "FileReviewRequest",
    "FileReviewResponse",
    "KnowledgeResult",
    "PatchReviewRequest",
    "PatchReviewResponse",
    "PatchTriggerSource",
    "ProoflineClient",
    "ProoflineError",
    "RepositoryGuidance",
    "RepositoryNames",
    "RerunResponse",
    "ReviewFilters",
    "ReviewOutcome",
    "ReviewPage",
    "review_codequality",
    "RevisionResponse",
    "RunNowMode",
    "RunNowRefusal",
    "RunNowRequest",
    "RunNowResponse",
    "ScanRequestBody",
    "ScanResponse",
    "SecretStr",
    "StartSession",
    "StopResponse",
    "UploadedReport",
    "__version__",
    "models",
]
