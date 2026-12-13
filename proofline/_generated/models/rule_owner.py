from enum import StrEnum


class RuleOwner(StrEnum):
    BUILT_IN = "BUILT_IN"
    CONFIGURATION_FILE = "CONFIGURATION_FILE"
    ENTERPRISE = "ENTERPRISE"
    ENVIRONMENT = "ENVIRONMENT"
    GUIDELINE_FILE = "GUIDELINE_FILE"
    LEARNED = "LEARNED"
    ORGANIZATION = "ORGANIZATION"
    REPOSITORY = "REPOSITORY"
    TEAM = "TEAM"

    def __str__(self) -> str:
        return str(self.value)
