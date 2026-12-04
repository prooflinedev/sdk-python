from enum import StrEnum


class ReviewPosture(StrEnum):
    DEEP = "DEEP"
    QUICK = "QUICK"
    STANDARD = "STANDARD"

    def __str__(self) -> str:
        return str(self.value)
