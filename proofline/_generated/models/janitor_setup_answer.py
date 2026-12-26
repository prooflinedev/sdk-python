from enum import StrEnum


class JanitorSetupAnswer(StrEnum):
    NO = "no"
    YES = "yes"

    def __str__(self) -> str:
        return str(self.value)
