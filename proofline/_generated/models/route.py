from enum import StrEnum


class Route(StrEnum):
    CODE = "CODE"
    CODE_AND_ENVIRONMENT = "CODE_AND_ENVIRONMENT"
    ENVIRONMENT = "ENVIRONMENT"
    OUT_OF_SCOPE = "OUT_OF_SCOPE"

    def __str__(self) -> str:
        return str(self.value)
