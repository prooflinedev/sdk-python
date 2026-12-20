from enum import StrEnum


class MemberProvider(StrEnum):
    GITLAB = "gitlab"

    def __str__(self) -> str:
        return str(self.value)
