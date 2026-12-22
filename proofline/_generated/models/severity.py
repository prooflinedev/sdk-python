from enum import StrEnum


class Severity(StrEnum):
    CRITICAL = "CRITICAL"
    NOTE = "NOTE"
    SERIOUS = "SERIOUS"
    WARNING = "WARNING"

    def __str__(self) -> str:
        return str(self.value)
