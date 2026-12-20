from enum import StrEnum


class QuestionStatusType0(StrEnum):
    ANSWERED = "ANSWERED"
    PENDING = "PENDING"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
