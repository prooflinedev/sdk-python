from enum import StrEnum


class StoredRuleOwner(StrEnum):
    ENTERPRISE = "enterprise"
    ORGANIZATION = "organization"

    def __str__(self) -> str:
        return str(self.value)
