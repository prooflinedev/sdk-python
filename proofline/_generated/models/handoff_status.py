from enum import StrEnum


class HandoffStatus(StrEnum):
    BROWSER_CONFIRMATION_REQUIRED = "BROWSER_CONFIRMATION_REQUIRED"

    def __str__(self) -> str:
        return str(self.value)
