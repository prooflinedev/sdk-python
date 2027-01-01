from enum import StrEnum


class AgenticQaFindingCategory(StrEnum):
    FUNCTIONAL = "FUNCTIONAL"
    VISUAL = "VISUAL"

    def __str__(self) -> str:
        return str(self.value)
