from enum import StrEnum


class PlanMethod(StrEnum):
    PATCH = "PATCH"
    PUT = "PUT"

    def __str__(self) -> str:
        return str(self.value)
