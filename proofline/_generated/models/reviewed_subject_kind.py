from enum import StrEnum


class ReviewedSubjectKind(StrEnum):
    ARTIFACT = "ARTIFACT"
    DEPLOYMENT = "DEPLOYMENT"
    GITHUB_WORKFLOW_RUN = "GITHUB_WORKFLOW_RUN"
    GIT_PATCH = "GIT_PATCH"
    GIT_REVISION = "GIT_REVISION"

    def __str__(self) -> str:
        return str(self.value)
