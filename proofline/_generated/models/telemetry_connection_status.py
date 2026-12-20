from enum import StrEnum


class TelemetryConnectionStatus(StrEnum):
    ACTIVE = "ACTIVE"
    DISCONNECTED = "DISCONNECTED"

    def __str__(self) -> str:
        return str(self.value)
