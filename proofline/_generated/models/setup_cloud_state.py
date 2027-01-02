from enum import StrEnum


class SetupCloudState(StrEnum):
    INVENTORY_SKIPPED = "inventory_skipped"
    IN_PROGRESS = "in_progress"
    LATER = "later"
    NOT_APPLICABLE = "not_applicable"
    READY = "ready"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
