from enum import StrEnum


class ReviewRunReasonCode(StrEnum):
    SPEND_LIMIT_REACHED = "SPEND_LIMIT_REACHED"
    WORLD_UNAVAILABLE = "WORLD_UNAVAILABLE"

    def __str__(self) -> str:
        return str(self.value)
