from enum import StrEnum


class AgenticQaRunPhaseType0(StrEnum):
    ENDED = "ENDED"

    def __str__(self) -> str:
        return str(self.value)
