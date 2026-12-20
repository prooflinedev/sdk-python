from enum import StrEnum


class TelemetryRegion(StrEnum):
    DE = "DE"
    US = "US"

    def __str__(self) -> str:
        return str(self.value)
