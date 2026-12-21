from enum import StrEnum


class Protection(StrEnum):
    NOT_REQUESTED = "NOT_REQUESTED"
    UNVERIFIED = "UNVERIFIED"

    def __str__(self) -> str:
        return str(self.value)
