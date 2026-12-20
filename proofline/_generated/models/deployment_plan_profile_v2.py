from enum import StrEnum


class DeploymentPlanProfileV2(StrEnum):
    APPLICATION_RELEASE_V1 = "APPLICATION_RELEASE_V1"
    OPENTOFU_INFRASTRUCTURE_V1 = "OPENTOFU_INFRASTRUCTURE_V1"

    def __str__(self) -> str:
        return str(self.value)
