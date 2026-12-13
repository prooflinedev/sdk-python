from enum import StrEnum


class NotificationSubjectKindType0(StrEnum):
    REPOSITORY = "REPOSITORY"

    def __str__(self) -> str:
        return str(self.value)
