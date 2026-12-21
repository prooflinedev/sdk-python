from enum import StrEnum


class ActionTargetType0(StrEnum):
    MODELS = "MODELS"
    REPOSITORIES = "REPOSITORIES"
    REVIEWS = "REVIEWS"

    def __str__(self) -> str:
        return str(self.value)
