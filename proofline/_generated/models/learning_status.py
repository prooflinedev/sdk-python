from enum import StrEnum


class LearningStatus(StrEnum):
    APPROVED = "approved"
    DECLINED = "declined"
    PROPOSED = "proposed"
    RETIRED = "retired"

    def __str__(self) -> str:
        return str(self.value)
