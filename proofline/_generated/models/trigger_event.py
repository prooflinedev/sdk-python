from enum import StrEnum


class TriggerEvent(StrEnum):
    BRANCH_PUSH = "BRANCH_PUSH"
    DEPLOYMENT = "DEPLOYMENT"
    RELEASE = "RELEASE"
    SCHEDULE = "SCHEDULE"
    TAG_PUSH = "TAG_PUSH"
    WORKFLOW_DISPATCH = "WORKFLOW_DISPATCH"

    def __str__(self) -> str:
        return str(self.value)
