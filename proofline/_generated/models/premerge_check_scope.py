from enum import StrEnum


class PremergeCheckScope(StrEnum):
    ORGANIZATION = "ORGANIZATION"
    REPOSITORY = "REPOSITORY"

    def __str__(self) -> str:
        return str(self.value)
