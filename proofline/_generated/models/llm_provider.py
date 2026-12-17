from enum import StrEnum


class LlmProvider(StrEnum):
    ANTHROPIC = "ANTHROPIC"
    CUSTOM = "CUSTOM"
    DEPLOYMENT = "DEPLOYMENT"
    GOOGLE = "GOOGLE"
    OPENAI = "OPENAI"

    def __str__(self) -> str:
        return str(self.value)
