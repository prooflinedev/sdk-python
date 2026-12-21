from enum import StrEnum


class SetupAgentStepKindType0(StrEnum):
    CHECKS = "CHECKS"
    CLOUD = "CLOUD"
    DEPLOYMENT = "DEPLOYMENT"
    DEVELOPERS = "DEVELOPERS"
    DOMAINS = "DOMAINS"
    ENVIRONMENT_SETUP = "ENVIRONMENT_SETUP"
    FINISH = "FINISH"
    NEW_ENVIRONMENT = "NEW_ENVIRONMENT"

    def __str__(self) -> str:
        return str(self.value)
