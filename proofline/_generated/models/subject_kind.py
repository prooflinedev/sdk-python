from enum import StrEnum


class SubjectKind(StrEnum):
    AWS_CONNECTION = "AWS_CONNECTION"
    DEVELOPER = "DEVELOPER"
    DRAFT = "DRAFT"
    ENVIRONMENT = "ENVIRONMENT"
    ORGANIZATION = "ORGANIZATION"
    REPOSITORY = "REPOSITORY"

    def __str__(self) -> str:
        return str(self.value)
