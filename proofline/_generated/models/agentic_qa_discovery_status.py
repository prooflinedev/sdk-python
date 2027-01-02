from enum import StrEnum


class AgenticQaDiscoveryStatus(StrEnum):
    ALREADY_COVERED = "ALREADY_COVERED"
    CREATED = "CREATED"
    LIMIT_REACHED = "LIMIT_REACHED"
    NOT_CHECKED = "NOT_CHECKED"
    NO_DEPLOYMENT_ADDRESS = "NO_DEPLOYMENT_ADDRESS"
    NO_ENVIRONMENT = "NO_ENVIRONMENT"
    PENDING = "PENDING"
    PERMISSION_LOST = "PERMISSION_LOST"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
