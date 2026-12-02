from enum import StrEnum


class ModelBudgetBound(StrEnum):
    CODE_REVIEW_CEILING = "CODE_REVIEW_CEILING"
    DEPLOYMENT = "DEPLOYMENT"
    ORGANIZATION_CREDITS = "ORGANIZATION_CREDITS"

    def __str__(self) -> str:
        return str(self.value)
