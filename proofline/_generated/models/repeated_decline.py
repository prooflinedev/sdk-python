from enum import StrEnum


class RepeatedDecline(StrEnum):
    HELD = "HELD"
    RELEASED = "RELEASED"

    def __str__(self) -> str:
        return str(self.value)
