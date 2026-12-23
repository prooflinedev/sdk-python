from enum import StrEnum


class ReviewedSubjectRole(StrEnum):
    COMPANION = "COMPANION"
    PRIMARY = "PRIMARY"

    def __str__(self) -> str:
        return str(self.value)
