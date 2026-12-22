from enum import StrEnum


class DeploymentGapType0(StrEnum):
    AMBIGUOUS = "AMBIGUOUS"
    COVERAGE_INCOMPLETE = "COVERAGE_INCOMPLETE"
    NO_DEPLOYMENT_OBSERVED = "NO_DEPLOYMENT_OBSERVED"
    SOURCE_NOT_CONFIGURED = "SOURCE_NOT_CONFIGURED"

    def __str__(self) -> str:
        return str(self.value)
