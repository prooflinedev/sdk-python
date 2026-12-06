from enum import StrEnum


class DisconnectProvider(StrEnum):
    AWS = "AWS"
    AZURE = "AZURE"
    GCP = "GCP"
    SENTRY = "SENTRY"
    SLACK = "SLACK"

    def __str__(self) -> str:
        return str(self.value)
