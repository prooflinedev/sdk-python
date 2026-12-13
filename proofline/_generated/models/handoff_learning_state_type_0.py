from enum import StrEnum


class HandoffLearningStateType0(StrEnum):
    DECLINED = "DECLINED"

    def __str__(self) -> str:
        return str(self.value)
