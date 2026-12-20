from enum import StrEnum


class SsoConnectionStatus(StrEnum):
    DRAFT = "DRAFT"
    TESTED = "TESTED"

    def __str__(self) -> str:
        return str(self.value)
