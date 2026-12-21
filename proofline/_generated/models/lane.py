from enum import StrEnum


class Lane(StrEnum):
    BINDING = "BINDING"
    CLOUD = "CLOUD"
    EVIDENCE = "EVIDENCE"
    FIRST_REVIEW = "FIRST_REVIEW"
    GITHUB = "GITHUB"
    PROTECTION = "PROTECTION"
    REPOSITORIES = "REPOSITORIES"
    SEATS = "SEATS"

    def __str__(self) -> str:
        return str(self.value)
