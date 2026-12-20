from enum import StrEnum


class EnvironmentStatus(StrEnum):
    DEGRADED = "DEGRADED"
    INITIALIZING = "INITIALIZING"
    READY = "READY"
    SETUP_REQUIRED = "SETUP_REQUIRED"

    def __str__(self) -> str:
        return str(self.value)
