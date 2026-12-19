from enum import StrEnum


class UncheckedDimension(StrEnum):
    CODE_QUALITY = "code-quality"
    PRODUCTION_READINESS = "production-readiness"

    def __str__(self) -> str:
        return str(self.value)
