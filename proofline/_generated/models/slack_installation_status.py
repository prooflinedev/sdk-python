from enum import StrEnum


class SlackInstallationStatus(StrEnum):
    AWAITING_CREDENTIALS = "AWAITING_CREDENTIALS"
    CONNECTED = "CONNECTED"
    DISCONNECTED = "DISCONNECTED"
    FAILED = "FAILED"
    PREPARING = "PREPARING"

    def __str__(self) -> str:
        return str(self.value)
