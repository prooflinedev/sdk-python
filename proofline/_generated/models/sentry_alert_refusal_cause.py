from enum import StrEnum


class SentryAlertRefusalCause(StrEnum):
    METRIC_ALERT = "METRIC_ALERT"
    NO_LINKED_ENVIRONMENT = "NO_LINKED_ENVIRONMENT"
    SEVERAL_LINKED_ENVIRONMENTS = "SEVERAL_LINKED_ENVIRONMENTS"

    def __str__(self) -> str:
        return str(self.value)
