from enum import StrEnum


class MemoryHelperDecision(StrEnum):
    APPROVED = "approved"
    DECLINED = "declined"
    SUPERSEDED = "superseded"

    def __str__(self) -> str:
        return str(self.value)
