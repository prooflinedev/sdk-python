from enum import StrEnum


class JanitorCadence(StrEnum):
    MONTHLY = "monthly"
    NIGHTLY = "nightly"
    WEEKLY = "weekly"

    def __str__(self) -> str:
        return str(self.value)
