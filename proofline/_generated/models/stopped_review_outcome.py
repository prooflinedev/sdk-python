from enum import StrEnum


class StoppedReviewOutcome(StrEnum):
    FAILED = "FAILED"
    INCOMPLETE = "INCOMPLETE"

    def __str__(self) -> str:
        return str(self.value)
