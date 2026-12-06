from enum import StrEnum


class ServiceAccountGrantAccess(StrEnum):
    READ = "READ"
    WRITE = "WRITE"

    def __str__(self) -> str:
        return str(self.value)
