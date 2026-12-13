from enum import StrEnum


class ReviewMdMoveStatus(StrEnum):
    FAILED = "FAILED"
    OPENED = "OPENED"
    PENDING = "PENDING"

    def __str__(self) -> str:
        return str(self.value)
