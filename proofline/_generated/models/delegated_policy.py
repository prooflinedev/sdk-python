from enum import StrEnum


class DelegatedPolicy(StrEnum):
    RETENTION = "RETENTION"
    ROLE = "ROLE"

    def __str__(self) -> str:
        return str(self.value)
