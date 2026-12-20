from enum import StrEnum


class ConnectionStatus(StrEnum):
    CONNECTED = "CONNECTED"
    PENDING = "PENDING"
    PERMISSION_ERROR = "PERMISSION_ERROR"
    ROLE_UNAVAILABLE = "ROLE_UNAVAILABLE"
    UPGRADE_REQUIRED = "UPGRADE_REQUIRED"

    def __str__(self) -> str:
        return str(self.value)
