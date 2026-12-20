from enum import StrEnum


class TelemetryProvider(StrEnum):
    SENTRY = "SENTRY"

    def __str__(self) -> str:
        return str(self.value)
