from enum import StrEnum


class SetupDeploymentTargetKind(StrEnum):
    LATER = "later"
    NOTHING_DEPLOYED = "nothing_deployed"
    OTHER_HOST = "other_host"
    SUPPORTED_CLOUD = "supported_cloud"

    def __str__(self) -> str:
        return str(self.value)
